# Product requirements

## Brief and interpretation

Build a browser game in an initially empty repository where the player automates a farm with a drone using Python. Keep the project understandable and record requirements, implementation steps, and future work. The first release is a complete local single-player loop, not a hosted multiplayer service.

**Working title:** Sprout. **Audience:** curious programmers, beginners learning loops and conditions, and automation-game players. **Core promise:** write code, watch the drone carry it out, earn harvest income, improve the program, and unlock more of the farm.

## Core loop

1. Inspect the field and current mission.
2. Write or load a Python script using the drone API.
3. Run it and watch individual actions change the field.
4. Pause, step, stop, inspect errors, and edit the script.
5. Harvest crops for coins; finish missions and purchase unlocks.
6. Repeat with conditions, loops, and functions to automate more plots.

## First-release requirements

| ID | Requirement | Acceptance criterion |
| --- | --- | --- |
| F01 | Browser-based farm | A readable 6×6 field shows soil, crops, moisture, drone position, and tile inspection. |
| F02 | Python-driven drone | Scripts support variables, conditions, for/range, while, functions, returns, break, and continue. |
| F03 | Farming simulation | Tilling, planting, watering, growth, harvesting, movement, and waiting change deterministic state. |
| F04 | Economy and progression | Three crops, crop unlocks, an 8×8 expansion, and four sequential missions provide goals. |
| F05 | Playback controls | Run, pause/resume, single action stepping, stop, and playback speed work. |
| F06 | Useful feedback | Line-aware script errors, a bounded activity log, and live counters explain results. |
| F07 | Onboarding | A runnable starter, additional example scripts, and an in-game API guide make the first harvest easy. |
| F08 | Persistence | State, script, and speed save locally; reload restores valid progress; reset requires confirmation. |
| F09 | Accessible interface | Semantic controls, visible focus, keyboard editor support, reduced motion, and responsive layouts. |
| F10 | Reproducible project | One-command local launch, automated engine/interpreter/API tests, and maintained documentation. |

## Home farm rules

- Field coordinates start at `(0, 0)` in the northwest; x increases east, y increases south. Moving off an edge wraps around.
- The drone begins at `(0, 0)`. Three ripe wheat plots and 20 coins provide a quick start.
- Actions advance simulation ticks; wall-clock waiting does not grow crops. Pausing or stopping also stops farm time.
- Empty ground must be tilled before planting. Water allows growth for 24 ticks. Mature crops do not wilt.
- Wheat: seed 1, sale 5, growth 6 ticks, available initially.
- Carrot: seed 3, sale 12, growth 9 ticks, unlock 40 coins.
- Sunflower: seed 5, sale 20, growth 12 ticks, unlock 100 coins.
- Expansion: 150 coins, increases both dimensions from 6 to 8, retains existing crops and drone position.
- Wheat seeds remain affordable at zero coins via a free emergency wheat seed; no permanent bankruptcy state.
- Missions: harvest 3 crops (+20), plant 12 crops (+25), harvest 6 carrots (+60), earn 200 crop-sale coins (+100).
- Completed missions pay automatically once and remain complete. Crop-sale income excludes mission rewards.

## Boundaries and quality

- Python 3.10+ standard library backend and HTML, CSS, and JavaScript browser client. Local play has no third-party dependencies. Hosted single-player uses a pinned browser Python runtime and the same game API and save format.
- Script evaluation must use an allowlisted AST interpreter, never `eval` or `exec`. No imports, attributes, file/network/process access, or unrestricted host objects.
- Bounded request size, source length, syntax-tree size/depth, operations, call depth, numeric/string/list sizes, actions, and output prevent ordinary accidental runaway scripts.
- The development server binds to loopback. The hosted build must serve static files and perform simulation in the player's browser. See [hosting](HOSTING.md).
- Single-player saves are editable browser data, not an anti-cheat boundary. No accounts, multiplayer, cloud sync, idle/offline growth, packages, or unrestricted Python in version 1.

## Definition of done

The documented launch command serves the game; a first-time player can run an example, harvest, complete a mission, and purchase an unlock. Valid saved state survives reload. Script failures and stop retain only already-played changes. Automated tests and a real-browser pass validate primary interactions. Documentation describes implemented features and distinguishes remaining work.

## Breadworks expansion — implemented requirements

The approved next milestone adds a separate factory chapter to give players distinct logistics and optimization problems while retaining Home farm. It does not authorize or implement the entire future roadmap.

| ID | Requirement | Acceptance criterion |
| --- | --- | --- |
| B01 | Separate chapters | Switching preserves each chapter's world, program, and speed. Existing version 1 saves migrate into Home farm. |
| B02 | Cargo economy | Each ripe wheat plot yields 3 wheat, no automatic sale. Shared drone capacity starts at 8. |
| B03 | Typed inventories | Chest holds 48 items; machines have 12 input and 8 output slots. Invalid transfers leave items and time unchanged. |
| B04 | Production chain | Mill consumes 2 wheat per flour in 4 ticks; oven consumes 1 flour per bread in 6 ticks. Full outputs stop new batches. |
| B05 | Action clock | Each successful action advances every watered crop and each machine once. Queries and wall time do not advance the world. |
| B06 | Navigable map | Fixed 8×8 map with 24 growing plots, four building pads, and three rocks. Navigation yields visible one-tile actions with no wrapping or teleportation. |
| B07 | Factory programming | Named navigation, load/unload, cargo/storage/capacity queries, machine status, ticks, and lifetime deliveries fit the bounded interpreter. |
| B08 | Progression | Six sequential missions, three purchased upgrades, and repeatable timed delivery orders provide goals after the starter. |
| B09 | Feedback | Canvas buildings, tile inspection, cargo counts, input/output buffers, processing progress, bottleneck messages, and order timer reflect displayed state. |
| B10 | Recoverable saves | Save validation preserves inventories, upgrades, in-flight batches, and active orders. Export/import includes both chapters. |
| B11 | Playable examples | Starter, whole-field tending, repeatable farm-to-bakery, and stock-processing order scripts work within action limits. |

Factory starts with 30 coins, four ripe wheat plots, and 12 wheat in the chest. Growing area is x 0–5, y 0–3. Default building pads are chest (0,6), mill (3,6), oven (6,6), depot (7,3). Rocks are (6,2), (6,3), (3,4). The depot buys bread for 8 coins each.

Upgrades: cargo 8→16 for 50 coins, mill 4→2 ticks for 75, oven 6→3 ticks for 90. They do not consume a simulation tick. Existing batches keep their remaining duration. Mission goals are 4 flour, 4 baked bread, 4 delivered bread, 12 harvested plots, 20 delivered bread, and 50 delivered bread; rewards are 15, 20, 30, 40, 80, 150 coins respectively.

Optional orders unlock at 4 lifetime delivered bread: deliver 12 more within 180 action ticks for 40 coins. Stockpiles count; a delivery on the final tick succeeds. Failed orders preserve stock, sales, and mission progress and may be retried. Best completion time and completed-order count persist.

The original factory milestone was fixed-layout and single-drone; the team extension below adds a second drone. The continuous-operation milestone below extends its execution model. Later milestones below add movable layouts and bakery conveyors. Machine construction, power, research, and online leaderboards remain future scope. No language limit or local server boundary is relaxed for this chapter.

## Configurable crop-care milestone — implemented

Requested after the factory work: review The Farmer Was Replaced as a reference, deepen growing tasks with fertilizer/irrigation and related automation, and let players enable or disable complexity at their convenience.

| ID | Requirement | Acceptance criterion |
| --- | --- | --- |
| C01 | Independent options | Fertilizer, Irrigation, and Soil health can be toggled in any of eight combinations, separately per chapter. |
| C02 | Safe suspension | Disabling systems retains equipment, supplies, nutrients, and goals; no automatic reset or new resource grant. |
| C03 | Fertilizer economy | Six starting doses, purchases at the well, timed growth boost, once-per-crop treatment, harvest bonus, and supply queries. |
| C04 | Automated irrigation | Place sprinklers with 3×3 coverage, use a shared limited tank, refill at the well, and control the pump from Python. |
| C05 | Soil cycle | Harvests deplete nutrients and produce compost; depleted soil grows slowly; compost replenishes it. |
| C06 | Observable automation | Settings, supplies, pump status, soil inspection, sprinkler visuals, and extra goals explain current state. |
| C07 | Runnable guidance | Two shared examples work in all option combinations and both chapters; disabled commands report a clear error. |
| C08 | Save migration | Existing classic/factory saves acquire a disabled versioned care extension. Expansion preserves soil and sprinkler coordinates. |
| C09 | Deterministic bounds | New actions cost one tick; queries retain operation limits; invalid actions consume no supplies or coins. |

Exact implemented quantities, costs, deadlines, and APIs are in [CROP_CARE.md](CROP_CARE.md). These are game rules, not real-world agronomic guidance. Weather, pests, and diseases remain future work. Continuous controllers were delivered separately in the following milestone.

## Continuous operation — implemented

| ID | Requirement | Acceptance criterion |
| --- | --- | --- |
| D01 | Optional continuous mode | Both chapters offer bounded and resumable execution; existing 400-action mode remains intact. |
| D02 | Explicit continuation | Functions, expressions, loops, variables, and multi-tile routes resume after each action without replay. |
| D03 | Shared clock | One action advances all world systems exactly once; calculations, Pause, and wall time do not. |
| D04 | Responsive controls | Pause and Stop keep the last displayed action; Step performs at most one action; stale responses are ignored. |
| D05 | Bounded work | Each step has a 20,000-operation/100-message budget; source, values, calls, stacks, and checkpoint size are bounded. |
| D06 | Portable recovery | World and program position save together; reload/import/server restart restore paused; old saves default to bounded mode. |
| D07 | Ordered updates | Single-flight requests carry versioned checkpoints; source/world binding and response revisions prevent accidental mismatches. |
| D08 | Runnable automation | Continuous farming and bakery examples sustain production with all eight growing-option combinations. |
| D09 | Verification | Interpreter parity, deterministic retry, malformed checkpoints, failure boundaries, real HTTP tests, and browser controls are checked. |

This milestone serves one drone and retains full snapshots. The following team milestone adds multi-controller scheduling; later milestones below add layouts and conveyors. Extra factories, offline progress, and public hosting remain unimplemented. See [CONTINUOUS.md](CONTINUOUS.md) for exact limits, endpoint/schema details, and pause boundaries.


## Optional two-drone team — implemented

| ID | Requirement | Acceptance criterion |
| --- | --- | --- |
| E01 | Optional complexity | Breadworks offers solo modes and Drone team (2); Home farm stays single-drone. |
| E02 | Independent programs | Two editable bounded Python programs, distinct variables, cargo, positions and routes; starter farmer/courier pair. |
| E03 | One simulation clock | Read the starting world, plan up to one action per drone, resolve, then advance growth/machines/orders once. |
| E04 | Shared resource safety | Contested work takes alternating priority; retry queries on blocked actions; no duplicated items or negative stock. Separate air lanes permit movement crossings. |
| E05 | Visible coordination | Color/number-distinguished drones; per-drone cargo, action and blocked counts; labeled activity and source lines. |
| E06 | Recovery | Team errors identify the drone and commit neither action for that tick; paused reload/save/import bind both programs and world. |
| E07 | Compatibility | Missing team extension leaves old worlds/checkpoints unchanged; solo mode preserves parked Drone 2 inventory/code. |
| E08 | Verification | Shared clock, resource conservation, rotating pad priority, deadline deliveries, invalid checkpoints, HTTP resume, browser controls, and sustained all-option starter runs. |

Exact implemented semantics: [DRONE_TEAMS.md](DRONE_TEAMS.md). The broader feature comparison and ranked proposals are in [DESIGN_DIRECTION.md](DESIGN_DIRECTION.md); those proposals are not implemented APIs.


## Efficiency and reproducible challenges — implemented 2026-10-03

| ID | Requirement | Acceptance criterion |
| --- | --- | --- |
| G01 | Useful optimization feedback | Breadworks displays deliveries/100 ticks, tank water/loaf, empty travel, waits/transfers, and working/input-starved/output-full machine time. Every shared tick counts once. |
| G02 | Comparable attempts | Three versioned fixed scenarios support one or two drones. Starting snapshots and rules are deterministic; records are separated by scenario and drone count. |
| G03 | Real constraints | Rush: 12 bread/180 ticks; Waterwise: 12 bread/500 ticks/24 tank water; Full Buffers: 24 bread/240 ticks. Budget and target resolution automatically stops every execution mode. |
| G04 | Independent campaign | Starting/retrying a trial preserves both campaigns. Return restores world/programs/speed; the trial can be reopened, reloaded paused, exported and imported. |
| G05 | Experimentation | Retry preserves edited code and resets the fixed farm; campaign measurements can restart without advancing time. Fixed trial rules cannot be turned off to evade a budget. |
| G06 | Personal progress | Best, last and previous resolved results persist; successful results rank by ticks, then water, then empty moves. Reload cannot double-count a resolved attempt. |
| G07 | Runnable onboarding | Starter programs complete all six scenario/team combinations under the fixed budgets. |
| G08 | Compatibility | Optional validated metrics/trial/record extensions retain old save and checkpoint hashes until measurement begins. Bounded Python and local hosting remain unchanged. |

Exact rules, definitions, score bounds and schema are in [CHALLENGES.md](CHALLENGES.md). These measurements are totals, not time-series graphs; no online leaderboard, construction or new production recipe is included.

## Optional crop recycling — implemented 2026-10-03

| ID | Requirement | Acceptance |
| --- | --- | --- |
| R01 | Configurable campaign module | Breadworks switch defaults off; change only between programs; classic/trials reject configuration. Existing care toggles stay independent. |
| R02 | Useful harvest byproduct | One residue per enabled harvest goes into the 48-item well hopper; no extra cargo slot; no instant soil compost duplication. Full hopper rejects atomically. |
| R03 | Two buffered recipes | Composter: 2 residue → 2 compost / 6 ticks. Mixer: 1 compost → 2 fertilizer / 4 ticks. Both have 12 input / 8 output and reserve two output slots. |
| R04 | Player-controlled transport | Existing load/unload/navigation/query calls support three new items and pads. Shared 8/16 cargo and 48 chest capacities; every transfer is atomic. No automatic transport. |
| R05 | Production choice | Return compost for 40 soil nutrients or supply mixer for two fertilizer doses. Returned products enter shared care stock; bought/initial supplies cannot be loaded back out. |
| R06 | Visible diagnosis | Toggle, named map buildings, buffer/status/progress cards, lifetime totals, two non-reward return goals and an in-game reference. |
| R07 | One shared clock | Both new machines advance once after committed actions, regardless of drone count; paused/offline time adds no ticks. |
| R08 | Pause and recovery | Disable keeps stock and exact remaining batch time; transfers still work; re-enable resumes. Portable solo/team continuations retain items and batches. |
| R09 | Compatible conserved saves | Optional versioned extension; old item maps and checkpoint digests remain unchanged until enablement. Ledger includes stock, active ingredients and cumulative exports; malformed/lost/duplicated material fails validation. |
| R10 | Playable examples | Finite first-fertilizer demo and Continuous bakery/recycler controller; all eight growing-option combinations pass. Existing bakery and six challenge starters remain playable. |

Exact operational limits and schema are in [RECYCLING.md](RECYCLING.md). Original crop-care requirement C05 retains instant compost except when this independent module is on. Existing machines now support relocation as specified below. Bakery conveyors are delivered below. Extra buildings, recycling belts, fuel/power and recipes remain proposals.

## Workshop layout planning — implemented 2026-10-03

| ID | Requirement | Acceptance criterion |
| --- | --- | --- |
| L01 | Movable machines | Mill/oven and installed composter/mixer move to valid lane pads; chest/depot/well remain fixed. |
| L02 | Atomic layout changes | Reject crops, rocks, edges and overlaps before mutation. Whole-layout swaps work; uninstalled recycling pads remain reserved. |
| L03 | Preserved progress | Moving takes no ticks/coins and retains stock, batches, both drones, care and measurements. |
| L04 | Route-aware UI | Keyboard pad buttons, map preview, current/proposed shortest distances, compact/default previews, discard/apply, stock coordinates and inspection agree. |
| L05 | Compatible saves | Optional sparse version 1 layout; absent old worlds stay absent. Portable solo/team checkpoints retain layouts and restore paused. |
| L06 | Fair scenarios | Stop before editing; active orders block apply; fixed trials reject configuration and even empty layout extensions. |
| L07 | Playable comparison | Four-loaf delivery test works on defaults/custom pads; named-route solo/team/recycling examples sustain custom layouts. |

See [LAYOUTS.md](LAYOUTS.md) for exact pads, schemas and benchmark assumptions. Bakery conveyors are delivered below. Extra machine construction, costs and standalone blueprint sharing remain separate proposals.

## Bakery conveyors — implemented 2026-10-14

| ID | Requirement | Acceptance criterion |
| --- | --- | --- |
| V01 | Optional infrastructure | Campaign-only grain/flour/bread routes. Untouched old saves/checkpoint bindings remain unchanged; pause retains installed queues. |
| V02 | Bounded paths | Two to 32 unique cardinally adjacent pads with current-layout endpoints; crop/rock/unrelated/reserved building pads rejected. |
| V03 | Conserved transport | One item per segment; one pickup/hop per shared phase; full inputs create backpressure with no loss/duplication. Products made this phase move next phase. |
| V04 | Programmable policy | Strict boolean remote feed action and bounded status/item queries. Feed off drains; master pause freezes. |
| V05 | Fair shared resources | Both drones share gates with rotating contention; belts advance once. Automatic sales resolve normal order deadlines/missions once. |
| V06 | Safe construction | Config takes no coins/ticks. Live removal/reroute and incompatible machine relocation fail atomically; unchanged paths retain queues and counters. |
| V07 | Visible controls | Keyboard path drawing/backtracking, auto-route/network preview, editable feed/pause, queue/arrival cards, canvas arrows/items, guide and compatible mobile layout. |
| V08 | Recovery | Strict optional version 1 extension; pickup/arrival/queue ledger balance; portable solo/team continuations retain paths and stock and restore paused. |
| V09 | Playable examples | Finite four-loaf demo and Continuous farmer, with four-wheat reserve and all crop-care/recycling combinations supported. Manual tutorials remain usable with belts paused. |

See [CONVEYORS.md](CONVEYORS.md) for implemented timing, API and limits. Three independent tracks can cross but do not merge; splitters, research/costs, recycling belts and additional factories remain proposals.

## Conveyor stock targets — implemented 2026-10-16

| ID | Requirement | Acceptance criterion |
| --- | --- | --- |
| S01 | Optional policies | Per-route source reserve and optional destination target. Unpoliced legacy routes keep behavior and checkpoint identity. |
| S02 | Committed work | Target includes machine input, active batch ingredients and all transit stock; checked before each pickup. |
| S03 | Safe limit changes | No time/coins for workshop edits; queues, batches, cargo and counters remain. Lower limits hold future intake without destroying existing stock. |
| S04 | Explicit controls | Manual feed off and master pause take precedence. Clear removes only the policy; route rebuilds retain it unless explicitly removed. |
| S05 | Bounded Python | Two one-tick remote policy actions and two zero-tick queries; strict integers, None for unlimited, bread has no destination ceiling. |
| S06 | Shared gate fairness | Feed/set/clear on one route contend through the same rotating team resource. Transport still advances once per world tick. |
| S07 | Visible diagnosis | Route cards, intake reason, committed total, value bounds, balanced preset and sub-batch warning explain holds. |
| S08 | Recovery and fixed trials | Optional strict version 1 policy survives portable solo/team saves, restores paused, and remains excluded from fixed challenges. |
| S09 | Playable examples | Finite demo retains four wheat and delivers four bread; target-managed Continuous farmer sustains every care/recycling combination. |

Exact semantics, compatibility and endpoint are in [STOCK_TARGETS.md](STOCK_TARGETS.md). Limits regulate the existing three routes; generic storage logistics and splitters remain separate proposals.

## Bread sale/storage dispatch — implemented 2026-11-03

| ID | Requirement | Acceptance criterion |
| --- | --- | --- |
| D01 | Optional branch | A fourth oven→chest bread route requires the original sale route. Core Auto-connect remains three routes; first install defaults Sell. |
| D02 | Shared-source dispatch | Sell/Store force one destination; Balanced alternates successful pickups with eligible-branch fallback. At most one oven loaf picked per shared tick. |
| D03 | Conserved destinations | Mode changes affect future pickups only. Existing queues drain to their original destinations; full chest keeps queued items. Storage earns no sale/reward. |
| D04 | Storage policy | Oven reserve 0–8; chest-bread-plus-transit goal 0–48/None; all chest items still share 48 slots. |
| D05 | Safe construction | Both branch paths validate together, queue removal/layout guards remain. Empty storage removal drops its dispatcher; other world state stays intact. |
| D06 | Bounded controls | One-tick remote dispatch action and zero-tick query; two drones changing mode alternate priority. Independent gate changes can share a tick. |
| D07 | Save compatibility | Old three-route schemas/hashes stay unchanged; strict optional dispatcher stores mode and next preference with solo/team checkpoints. |
| D08 | Playable examples | Demo stores four bread and sells two; Continuous Balanced bakery sustains all care/recycling combinations. Live cards, modes, paths and policies explain holds. |

Exact rules, examples, bounds and API are in [BREAD_ROUTING.md](BREAD_ROUTING.md). General-purpose junctions, branch ratios, new machines and energy remain proposals.
