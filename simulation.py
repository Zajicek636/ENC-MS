"""Diskrétní simulace tandemového SHO balení → kontrola v SimPy.

Struktura modulu:
  * ``ServiceDist``, ``BreakPlan``, ``ScenarioConfig`` – konfigurace a validace vstupů,
  * ``generate_inputs``                 – generování náhodných vstupů (oddělené proudy),
  * ``simulate``                        – vlastní simulační model (SimPy),
  * metriky počítá samostatný modul ``metrics.py``.

Střídavé pauzy (volitelné, ``ScenarioConfig.breaks``): na každém pracovišti
proces ``break_schedule`` postupně posílá pracovníky na pauzu (nejvýše jeden
současně). Pauza žádá zdroj s vyšší prioritou než objednávky (``PriorityResource``),
takže nepřeruší rozpracovanou obsluhu, ale předběhne čekající objednávky.

Vazba na Petriho síť: každá změna stavu objednávky i začátek a konec pauzy odpálí
odpovídající přechod v ``petri_net.PetriNetMarking`` (t_arr, t_sB, t_eB, t_sK, t_eK,
t_bsB, t_beB, t_bsK, t_beK), který kontroluje proveditelnost a invarianty sítě.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np
import simpy

from petri_net import PetriNetMarking

BLOCK = 256  # velikost bloku generovaných čísel; zaručuje, že hodnota i-té objednávky
#              závisí jen na seedu a indexu i (ne na celkovém počtu objednávek)


@dataclass(frozen=True)
class ServiceDist:
    """Rozdělení doby obsluhy: 'erlang' (tvar k), 'exponential' nebo 'deterministic'."""

    distribution: str
    mean: float
    k: int = 1

    def validate(self, name: str) -> None:
        if self.distribution not in ("erlang", "exponential", "deterministic"):
            raise ValueError(f"{name}: nepodporované rozdělení {self.distribution!r}")
        if not (isinstance(self.mean, (int, float)) and math.isfinite(self.mean) and self.mean > 0):
            raise ValueError(f"{name}: střední hodnota musí být kladné konečné číslo, je {self.mean!r}")
        if self.distribution == "erlang" and (not isinstance(self.k, int) or self.k < 1):
            raise ValueError(f"{name}: tvar Erlangova rozdělení k musí být celé číslo ≥ 1")

    def sample(self, rng: np.random.Generator, size: int) -> np.ndarray:
        if self.distribution == "erlang":
            return rng.gamma(shape=self.k, scale=self.mean / self.k, size=size)
        if self.distribution == "exponential":
            return rng.exponential(scale=self.mean, size=size)
        return np.full(size, float(self.mean))

    def describe(self) -> str:
        if self.distribution == "erlang":
            return f"Erlang(k={self.k}, E={self.mean:g} min)"
        if self.distribution == "exponential":
            return f"Exp(E={self.mean:g} min)"
        return f"konst. {self.mean:g} min"


@dataclass(frozen=True)
class BreakPlan:
    """Střídavé pauzy: každý pracovník jednu pauzu délky ``length``.

    Na každém pracovišti chodí pracovníci na pauzu postupně (nejvýše jeden současně).
    Plánovaný začátek i-té pauzy pracoviště je window_start + i·length; skutečný začátek
    je nejdříve po skončení předchozí pauzy téhož pracoviště a až se některý pracovník
    uvolní (rozpracovaná objednávka se dokončí – pauza obsluhu nepřerušuje). Splatná
    pauza má přednost před čekajícími objednávkami (prioritní přechod v Petriho síti).
    """

    length: float
    window_start: float

    def validate(self, shift_length: float, max_staff: int) -> None:
        for name, v in (("délka pauzy", self.length), ("začátek okna pauz", self.window_start)):
            if not (isinstance(v, (int, float)) and math.isfinite(v)):
                raise ValueError(f"{name} musí být konečné číslo, je {v!r}")
        if self.length <= 0 or self.window_start < 0:
            raise ValueError("Délka pauzy musí být kladná a začátek okna nezáporný")
        if self.window_start + max_staff * self.length > shift_length:
            raise ValueError("Plán pauz se nevejde do směny (window_start + n·length > H)")

    def planned(self, i: int) -> float:
        return self.window_start + i * self.length

    def describe(self) -> str:
        return f"střídavé {self.length:g} min od t = {self.window_start:g} min"


@dataclass(frozen=True)
class ScenarioConfig:
    """Parametry jednoho simulačního scénáře (jednotka času: minuta)."""

    scenario_id: str
    load: str
    arrival_rate: float          # λ [obj./min]
    n_packers: int               # B
    n_checkers: int              # K
    total_staff: int             # N
    shift_length: float          # H [min]
    packing: ServiceDist
    checking: ServiceDist
    tags: tuple[str, ...] = field(default_factory=tuple)
    breaks: BreakPlan | None = None

    def validate(self) -> None:
        for name, v in (("B", self.n_packers), ("K", self.n_checkers), ("N", self.total_staff)):
            if not isinstance(v, int) or isinstance(v, bool):
                raise ValueError(f"{name} musí být celé číslo, je {v!r}")
        if self.n_packers < 1 or self.n_checkers < 1:
            raise ValueError("Na každém pracovišti musí být alespoň jeden zaměstnanec (B ≥ 1, K ≥ 1)")
        if self.n_packers + self.n_checkers != self.total_staff:
            raise ValueError(f"B + K = {self.n_packers + self.n_checkers} ≠ N = {self.total_staff}")
        if not (math.isfinite(self.arrival_rate) and self.arrival_rate >= 0):
            raise ValueError(f"Intenzita příchodů musí být konečná a nezáporná, je {self.arrival_rate!r}")
        if not (math.isfinite(self.shift_length) and self.shift_length > 0):
            raise ValueError(f"Délka směny H musí být kladná a konečná, je {self.shift_length!r}")
        self.packing.validate("balení")
        self.checking.validate("kontrola")
        if self.breaks is not None:
            self.breaks.validate(self.shift_length, max(self.n_packers, self.n_checkers))


@dataclass
class OrderInputs:
    """Předgenerované vstupy: i-tá objednávka má vlastní čas příchodu a doby obou operací."""

    arrival_times: np.ndarray
    packing_times: np.ndarray
    checking_times: np.ndarray
    seed: int | None = None

    def __post_init__(self) -> None:
        a = np.asarray(self.arrival_times, dtype=float)
        p = np.asarray(self.packing_times, dtype=float)
        c = np.asarray(self.checking_times, dtype=float)
        if not (len(a) == len(p) == len(c)):
            raise ValueError("Vstupní pole musí mít stejnou délku")
        if len(a) and (np.any(np.diff(a) < 0) or a[0] < 0):
            raise ValueError("Časy příchodů musí být nezáporné a neklesající")
        if np.any(p < 0) or np.any(c < 0):
            raise ValueError("Doby obsluhy nesmí být záporné")
        self.arrival_times, self.packing_times, self.checking_times = a, p, c


def _draw_blocks(sampler, n: int, rng: np.random.Generator) -> np.ndarray:
    """Losuje po blocích pevné velikosti, aby i-tá hodnota nezávisela na n."""
    blocks, total = [], 0
    while total < n:
        blocks.append(sampler(rng, BLOCK))
        total += BLOCK
    return np.concatenate(blocks)[:n] if blocks else np.empty(0)


def generate_inputs(cfg: ScenarioConfig, seed: int) -> OrderInputs:
    """Vygeneruje vstupy jedné replikace.

    Tři nezávislé proudy náhodných čísel (SeedSequence.spawn): příchody, balení, kontrola.
    Příchody: kumulované standardní exponenciální intervaly dělené λ, ponechány časy < H.
    Stejný seed ⇒ stejné vstupy pro všechna rozdělení B/K téhož zatížení (párový návrh,
    společná náhodná čísla). Při vyšší λ jde o tutéž posloupnost intervalů zkrácenou
    v poměru λ_base/λ_high; doby obsluhy i-té objednávky zůstávají stejné.
    """
    cfg.validate()
    s_arr, s_pack, s_check = np.random.SeedSequence(seed).spawn(3)
    rng_a = np.random.default_rng(s_arr)
    rng_p = np.random.default_rng(s_pack)
    rng_c = np.random.default_rng(s_check)

    if cfg.arrival_rate == 0:
        arrivals = np.empty(0)
    else:
        times, last = [], 0.0
        while last < cfg.shift_length:
            block = np.cumsum(rng_a.exponential(1.0, BLOCK)) / cfg.arrival_rate + last
            times.append(block)
            last = block[-1]
        allt = np.concatenate(times)
        arrivals = allt[allt < cfg.shift_length]  # příchody v intervalu [0, H)
    n = len(arrivals)
    packing = _draw_blocks(cfg.packing.sample, n, rng_p)
    checking = _draw_blocks(cfg.checking.sample, n, rng_c)
    return OrderInputs(arrivals, packing, checking, seed=seed)


@dataclass
class RunRecord:
    """Surový výstup jednoho běhu: časové značky každé objednávky a log sítě."""

    config: ScenarioConfig
    seed: int | None
    # sloupce: t_arr, t_start_pack, t_end_pack, t_start_check, t_end_check
    times: np.ndarray
    fired: dict[str, int]
    log: list = field(default_factory=list)
    # pauzy: (pracoviště 'B'/'K', plánovaný začátek, skutečný začátek, konec)
    breaks: list = field(default_factory=list)


def simulate(cfg: ScenarioConfig, inputs: OrderInputs, check_invariants: bool = True,
             keep_log: bool = False) -> RunRecord:
    """Spustí jeden běh v novém prostředí s novými zdroji.

    Po H se nové objednávky negenerují; rozpracované objednávky se nechají doběhnout,
    aby bylo možné doběh vykázat zvlášť. Stav v okamžiku H se určuje z časových značek
    (``metrics.py``), takže doběh po H se do ukazatelů intervalu [0, H] nezapočítá.
    """
    cfg.validate()
    if len(inputs.arrival_times) and inputs.arrival_times[-1] >= cfg.shift_length:
        raise ValueError("Vstupy obsahují příchod v čase ≥ H")

    env = simpy.Environment()
    # PriorityResource: požadavek pauzy (priorita 0) má přednost před objednávkami
    # (priorita 1); mezi objednávkami zůstává FIFO (stejná priorita ⇒ pořadí požadavků).
    packers = simpy.PriorityResource(env, capacity=cfg.n_packers)
    checkers = simpy.PriorityResource(env, capacity=cfg.n_checkers)
    net = PetriNetMarking(cfg.n_packers, cfg.n_checkers, check=check_invariants, keep_log=keep_log,
                          breaks=cfg.breaks is not None)
    n = len(inputs.arrival_times)
    rec = np.full((n, 5), np.nan)
    break_log: list[tuple[str, float, float, float]] = []
    ORDER_PRIO, BREAK_PRIO = 1, 0

    def consistency() -> None:
        # Značení sítě musí odpovídat obsazenosti zdrojů SimPy. SimPy přidělí uvolněný
        # zdroj čekajícímu požadavku o krok dříve, než proces požadavku pokračuje
        # (a odpálí t_sB/t_sK), proto platí S ≤ count ≤ kapacita, nikoli vždy rovnost.
        if check_invariants:
            assert net.m["S_B"] + net.m["Pz_B"] <= packers.count <= cfg.n_packers, (net.m, packers.count)
            assert net.m["S_K"] + net.m["Pz_K"] <= checkers.count <= cfg.n_checkers, (net.m, checkers.count)

    def order(i: int):
        # fronta před balením → balení
        with packers.request(priority=ORDER_PRIO) as req:
            yield req
            rec[i, 1] = env.now
            net.fire("t_sB", env.now, i)
            consistency()
            yield env.timeout(inputs.packing_times[i])
        # zdroj balení je uvolněn opuštěním bloku with – nedržíme ho během čekání na kontrolu
        rec[i, 2] = env.now
        net.fire("t_eB", env.now, i)
        consistency()
        # fronta před kontrolou → kontrola
        with checkers.request(priority=ORDER_PRIO) as req:
            yield req
            rec[i, 3] = env.now
            net.fire("t_sK", env.now, i)
            consistency()
            yield env.timeout(inputs.checking_times[i])
        rec[i, 4] = env.now
        net.fire("t_eK", env.now, i)
        consistency()

    def source():
        for i, t in enumerate(inputs.arrival_times):
            yield env.timeout(t - env.now)
            rec[i, 0] = env.now
            net.fire("t_arr", env.now, i)
            env.process(order(i))

    def break_schedule(res, n_staff: int, st: str):
        # pracovníci téhož pracoviště chodí na pauzu postupně (střídavě)
        plan = cfg.breaks
        for i in range(n_staff):
            planned = plan.planned(i)
            if planned > env.now:
                yield env.timeout(planned - env.now)
            with res.request(priority=BREAK_PRIO) as req:
                yield req
                start = env.now
                net.fire(f"t_bs{st}", env.now)
                consistency()
                yield env.timeout(plan.length)
            net.fire(f"t_be{st}", env.now)
            consistency()
            break_log.append((st, planned, start, env.now))

    env.process(source())
    if cfg.breaks is not None:
        env.process(break_schedule(packers, cfg.n_packers, "B"))
        env.process(break_schedule(checkers, cfg.n_checkers, "K"))
    env.run()  # konečný počet objednávek ⇒ simulace skončí po doběhu všech

    if check_invariants and n:
        if not np.all(np.isfinite(rec)):
            raise AssertionError("Některá objednávka nedoběhla")
        if not np.all(np.diff(rec, axis=1) >= -1e-12):
            raise AssertionError("Porušeno pořadí operací (kontrola před balením?)")
    return RunRecord(cfg, inputs.seed, rec, dict(net.fired), net.log, break_log)
