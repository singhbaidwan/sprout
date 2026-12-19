# Sprout — program your farm

**Write Python. Fly your drone. Grow an automated farm.**

Sprout is a playable, single-player browser game with a Python simulation. Write a short program, watch your drone work, earn harvest income, and improve your routine. Local play requires **no third-party dependencies**. The [ChatGPT Sites build](docs/HOSTING.md) runs the same Python simulation in your browser.

[Play Sprout on ChatGPT Sites](https://sprout-automation-farm.futurebramble128.chatgpt.site) · Private release. Sign in with the owning ChatGPT account.

**Status:** two playable chapters. Start with Home farm, then build a working wheat → flour → bread production line in **The Breadworks**. Breadworks includes an optional two-drone team, three reproducible challenges, an efficiency dashboard, optional residue → compost → fertilizer production, saved workshop layouts, programmable bakery conveyors, stock targets, and sale/storage bread dispatch. The [roadmap](docs/ROADMAP.md) distinguishes implemented mechanics from proposed splitters and power.

## Quick start

Requirements: **Python 3.10+**, Git to clone the project, and a modern browser. No `pip install`, Node.js installation, or frontend build is required to play.

```sh
git clone https://github.com/singhbaidwan/sprout.git
cd sprout
python3 run.py
```

Open [http://localhost:8000](http://localhost:8000). Keep the terminal running while playing. Press **Ctrl+C** in the terminal to stop the server.

If you already have this project, run `python3 run.py` from its root directory. On Windows, `py run.py` also works when the Python launcher is installed.

If port 8000 is busy:

```sh
python3 run.py --port 8080
```

Then open [http://localhost:8080](http://localhost:8080).

## Your first harvest

Your drone starts at `(0, 0)` on a 6×6 farm with 20 coins and three ripe wheat plots. The editor already contains a runnable example. Click **Run code** to harvest the wheat, replant the row, water it, and complete the first mission.

An example of the player language:

```python
for plot in range(get_size()):
    if can_harvest():
        harvest()

    if get_crop() == None:
        till()
        plant("wheat")

    water()
    move("east")
```

Moving past an edge wraps around. Each successful drone action advances the farm by one tick. Watered crops grow during those ticks; simply waiting in the browser does not grow them.

## Try the factory chapter

Select **02 · The Breadworks** at the top of the game. Its starter program turns 8 wheat into 4 loaves, sells them at the depot, and completes the opening three missions. Each chapter keeps its own progress and program.

- Harvest wheat into limited drone cargo; transfer items through a storage chest, mill, oven, and delivery depot.
- Use `navigate_to()`, `load()`, `unload()`, inventory queries, and machine status to program logistics around obstacles.
- Diagnose full buffers and missing ingredients in a live production dashboard. Machines keep working during every drone action.
- Complete six factory missions, purchase three upgrades, and deliver timed orders to beat your personal record.
- Learn with four new examples: **First bread**, **Harvest & store**, **Farm to bakery**, and **Order runner**.

This chapter supports solo bounded/continuous programs, an optional two-drone team, and movable workshop machines. Additional machine construction and power grids remain future work. See the [Breadworks guide](docs/PLAYER_GUIDE.md#the-breadworks--factory-chapter).

## Design your workshop

Stop your Breadworks program and open **Workshop layout** below the map. Move the mill, oven and installed recycling machines onto valid lane pads. Preview route distances, try **Compact workshop**, then **Apply layout**. Moves keep stock and active batches and cost no coins or ticks. Named Python routes follow the machines. Finish an active order before applying; challenges keep fixed maps.

Use **Layout delivery test** to compare the same four-loaf program: on a fresh farm, defaults take 54 ticks and the compact preset takes 48. Export a save to compare identical worlds. [Placement rules, saves and measurements](docs/LAYOUTS.md).

## Automate transport with conveyors

Stop in Breadworks, open **Conveyor workshop**, choose **Auto-connect bakery**, then **Apply routes**. Draw custom lane paths to change capacity and travel delay. Each segment holds one item, and each world tick moves items at most one pad; full inputs back up the queue.

Load **Conveyor delivery** for a finite four-loaf demo, then **Conveyor farmer** for Continuous crop-care and recycling automation. Use `set_conveyor_feed("grain", False)` to drain a line, and `conveyor_items()` / `conveyor_status()` to program its policy. Pausing keeps every queued item. [Rules, Python API and saves](docs/CONVEYORS.md).

## Keep reserves and regulate production

In Conveyor workshop, choose a built route and set **Stock targets**. Reserve wheat for drone jobs or cap the mill/oven's committed ingredients, including active batches and in-transit items. Policies run every tick while your program works elsewhere. Balanced stock targets offers a starting preset; Clear restores manual-feed behavior.

Load **Stock target demo** to deliver four loaves while retaining four chest wheat, or **Target-managed farmer** for Continuous care/recycling automation. Python can use `set_conveyor_policy("grain", 4, 6)` and read the saved limits. [Stock policy rules, API and saves](docs/STOCK_TARGETS.md).

## Sell bread or keep it for later

Add the optional **Bread storage: oven → chest** route in Conveyor workshop. Bread dispatch can **Sell**, **Store**, or alternate eligible routes in **Balanced** mode. Both tracks share one oven pickup per tick; switching modes keeps in-flight destinations unchanged. Stored bread uses chest space and earns coins only when delivered to the depot.

Try **Bread branch demo** to store four loaves and sell two, or **Balanced bakery** for Continuous farming with a four-loaf stockpile. `set_bread_routing("balanced")` lets Python choose the policy. [Dispatch rules, API and saves](docs/BREAD_ROUTING.md).

## Recycle your harvests

In Breadworks, Stop your program and open **Crop recycling** below the production line. Enable it, then load **First recycled fertilizer**. Harvest residue collects at the well; drones feed a composter and choose between returning compost for soil care or supplying a mixer for fertilizer. Enable Soil health and/or Fertilizer to use the returned supplies.

**Recycling autopilot** selects Continuous mode and handles the new chain alongside growing and bread deliveries. Live stock cards show full buffers and paused batches; two return goals track your progress. Turning recycling off pauses it and keeps your materials. All new cargo and machines support both drones; the supplied recycling example is solo. See [exact rules and transport API](docs/RECYCLING.md).

## Cooperate with two drones

In Breadworks, choose **Run mode → Drone team (2)**, then **Load team starter** and **Run code**. A green farmer grows and stores wheat while a blue courier mills, bakes, and delivers. Switch **Editing** between the two independent programs. Each drone has its own cargo; both share storage, supplies, coins, and one simulation clock.

Pause, Step, and saved continuations work for the whole team. Switching back to solo mode parks Drone 2 and keeps its cargo. The dashboard reports each drone's cargo, actions, and blocked attempts. See [Drone teams](docs/DRONE_TEAMS.md) for conflict rules and [Design direction](docs/DESIGN_DIRECTION.md) for research and proposed gameplay improvements.

## Beat your automation record

In Breadworks, choose **Bakery Rush**, **Waterwise Harvest**, or **Full Buffers** with **1 or 2 drones**. Each starts a separate challenge farm with fixed supplies, rules, deadlines, and working starter code. Stop to edit, then **Retry with my code** to improve. Your campaign stays saved; **Return to farm** restores it.

The **Efficiency dashboard** measures bread throughput, water spent, empty travel, and machine time spent working, waiting for input, or blocked by full output. Personal records compare attempts for the same scenario and team size. Waterwise adds a 24-water budget, so irrigation choices matter. Use Continuous for its 500-tick deadline. See [challenge rules and starter baselines](docs/CHALLENGES.md).

## Customize crop growing

Open **Growing options** and independently enable:

- **Fertilizer:** feed crops, buy supplies, speed up growth, and improve harvests.
- **Irrigation:** install sprinklers, manage a shared water tank, and program refill trips.
- **Soil health:** track nutrients, collect crop residue, and restore depleted ground with compost.

Use **Smart crop care** or **Sprinkler network** from the example menu. There are three additional growing goals per chapter. Options default off and can be changed between runs; switching them off keeps equipment, supplies, and progress. See the [crop-care rules and Python API](docs/CROP_CARE.md).

## Keep the farm running

Load **Continuous autopilot** in either chapter, then press **Run code**. It tends crops and, in Breadworks, keeps the bakery supplied and delivers bread. It also handles the growing options you enable.

Continuous mode supports long-running loops, **Pause**, one-action **Step**, and **Stop**. It saves variables and program position with the farm after every action. Reloads restore paused; **Resume** picks up where you left off. Stop first to edit code or change options. There is no offline growth. See the [continuous automation guide](docs/CONTINUOUS.md).

## Home farm and shared features

- Program a drone to move, till, plant, water, harvest, and wait.
- Use variables, conditions, loops, functions, and state queries to automate the farm.
- Grow wheat, carrots, and sunflowers; spend coins on crop unlocks and an 8×8 field.
- Complete four missions and continue experimenting after the campaign.
- Run, pause, resume, step through one action, stop, and change playback speed.
- Edit highlighted code with indentation support, line numbers, and line-specific errors.
- Load four example programs and consult the in-game Python API guide.
- Inspect plots visually or through a text table.
- Save farm progress, code, and speed automatically in your browser; export and import JSON backups.

**Keyboard:** Ctrl/Cmd + Enter runs or pauses; Tab indents; Shift + Tab unindents. The layout adapts to desktop and phone screens.

## How Python works here

Both the simulation and script interpreter are written in Python. Player programs use a **deliberately limited Python subset**, evaluated by an allowlisted AST interpreter. They are not arbitrary Python programs: imports, packages, attributes, file/network access, and several advanced language features are unavailable.

**Bounded run** allows up to **400 drone actions** and **20,000 interpreter operations**. **Continuous** executes one action per request with a fresh 20,000-operation quota and a bounded portable checkpoint. Computation-only infinite loops, excessive output, and oversized values stop with an error. See the [full language and command reference](docs/PLAYER_GUIDE.md).

In Bounded run, the Python runtime simulates a bounded run and returns action frames for playback. Pause freezes playback, and Stop keeps only the actions already displayed. Variables reset on the next run, while farm progress persists.

## Saves and hosting

Progress lives in browser storage on this device. Refreshing restores displayed actions and editor text. Continuous controllers restore paused with their variables and program position; bounded playback queues are discarded. Reset requires an in-game confirmation.

Each site address has its own browser storage, including localhost and ChatGPT Sites. Use **Export save** for a portable JSON copy and **Import save** to transfer it. Imports are validated before confirmation and retain a device-local backup. Original version 1 saves migrate automatically. Browser data removal can erase progress.

The local Python server binds to loopback. Releases on ChatGPT Sites use a separate static build that runs Python in a browser worker. See the [hosting guide](docs/HOSTING.md) for build, preview, and publishing steps.

## Development and tests

Run from the project root:

```sh
python3 -m unittest discover -s tests -v
```

The Python regression suite covers both campaigns, conserved factory items, atomic transfers, obstacles, machine timing, delivery deadlines, save migration, upgrades, all eight combinations of growing options, irrigation/soil/fertilizer rules, language limits, continuous execution/checkpoint recovery, deterministic retries, two-drone arbitration/conservation, fixed challenge budgets, old checkpoint compatibility, measurement accuracy, isolated trial saves, HTTP endpoints, and optional recycling conservation, machine reservations, stock limits, toggles new solo/team save recovery, atomic machine placement, moved routes, layout-aware controllers, conveyor conservation/backpressure, safe draining and rebuilding, and all sixteen care/recycling conveyor-farmer variants, and stock-policy limits, preserved continuations and target-managed farming. Tests use temporary loopback sockets. This milestone is validated locally on Python 3.12; prior milestones were also validated on Python 3.14. GitHub Actions now runs a Python 3.10–3.14 matrix plus JavaScript syntax checks; remote CI results are separate from local validation.

Optional JavaScript syntax checks, if Node.js is available (POSIX shell):

```sh
node --input-type=module --check < static/app.js
node --input-type=module --check < static/farm.js
node --input-type=module --check < static/factory-ui.js
node --input-type=module --check < static/cultivation-ui.js
node --input-type=module --check < static/challenges-ui.js
node --input-type=module --check < static/recycling-ui.js
node --input-type=module --check < static/layout-rules.js
node --input-type=module --check < static/layout-ui.js
node tests/challenge_records.mjs
node tests/layout_rules.mjs
node --input-type=module --check < static/conveyor-rules.js
node --input-type=module --check < static/conveyor-ui.js
node tests/conveyor_rules.mjs
```

There is no build step or hot reload. After changing browser files, reload the page. Restart the Python process after changing backend files.

```text
sprout/
├── run.py                  # Local server entry point
├── farm/
│   ├── engine.py           # State, crops, economy, missions, upgrades
│   ├── cultivation.py      # Optional fertilizer, irrigation, soil care
│   ├── factory.py          # Cargo, recipes, routes, delivery goals
│   ├── recycling.py        # Optional conserved byproduct production
│   ├── layout.py           # Atomic machine placement and optional save schema
│   ├── conveyors.py        # Bounded queues, feed gates, paths and shared transport
│   ├── stock_policy.py     # Optional source reserves and committed-work targets
│   ├── bread_routing.py    # Optional shared oven dispatch and branch preference
│   ├── efficiency.py       # Shared-clock measurement windows
│   ├── challenges.py       # Fixed trial rules and score validation
│   ├── team.py             # Two bounded controllers, one clock
│   ├── world.py            # Scenario selection and validation
│   ├── saves.py            # Portable envelopes and legacy migration
│   ├── interpreter.py      # Bounded player-language execution
│   ├── continuous.py       # Resumable interpreter and portable checkpoints
│   └── server.py           # Static assets and JSON API
├── static/                 # Browser interface and canvas renderer
├── examples/               # Runnable programs shared with the UI
├── tests/                  # Engine, interpreter, and HTTP tests
└── docs/                   # Requirements, design, guides, and work log
```

When changing game rules or the player API, update the examples, relevant tests, guide, and development log together. Save-format changes need an explicit migration plan.

Completed, verified features and milestones are committed and pushed to `origin` before starting the next milestone, as requested by the repository owner. See [project working agreements](AGENTS.md).

## Where the game could go next

Cooperating drones, efficiency measurements, challenges, crop recycling and machine layout planning are implemented. Limited bakery conveyors are also implemented. Stock targets now regulate sources and destination work. Sale/storage bread dispatch is implemented. General-purpose junctions, branch ratios and new production choices remain proposals. Extra machines, power, research, and larger fleets remain proposals. See the [reference-game research and design priorities](docs/DESIGN_DIRECTION.md).

Read the [roadmap](docs/ROADMAP.md) for completion criteria and the scheduling/save design.

## Documentation

| Document | Contents |
| --- | --- |
| [Requirements](docs/REQUIREMENTS.md) | Scope, game rules, and acceptance criteria |
| [Player guide](docs/PLAYER_GUIDE.md) | Controls, examples, command API, and troubleshooting |
| [Automation challenges](docs/CHALLENGES.md) | Fixed scenarios, measurements, personal records, and separate trial saves |
| [Continuous automation](docs/CONTINUOUS.md) | Long-running programs, checkpoints, limits, and recovery |
| [Crop recycling](docs/RECYCLING.md) | Byproduct recipes, transport, toggles, conservation, and examples |
| [Workshop layouts](docs/LAYOUTS.md) | Movable machines, route previews, delivery test, and saves |
| [Conveyors](docs/CONVEYORS.md) | Lane routes, bounded queues, Python feed controls, draining and saves |
| [Stock targets](docs/STOCK_TARGETS.md) | Source reserves, committed-work limits, feedback, Python policies and saves |
| [Bread routing](docs/BREAD_ROUTING.md) | Optional storage branch, shared dispatch, modes and portable continuations |
| [Crop care](docs/CROP_CARE.md) | Configurable systems, supplies, equipment, and automation API |
| [Architecture](docs/ARCHITECTURE.md) | Modules, state, execution, storage, and limits |
| [Roadmap](docs/ROADMAP.md) | Suggested improvements and programmable factory concept |
| [Development log](docs/DEVELOPMENT_LOG.md) | Completed work, decisions, validation, and next steps |
