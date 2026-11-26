# 📅 Software Project Planning — Microsoft Project

![Microsoft Project](https://img.shields.io/badge/Microsoft_Project-217346?logo=microsoft&logoColor=white)
![Project Management](https://img.shields.io/badge/Project_Management-WBS_·_PERT_·_Gantt-1f3a68)

Full schedule of a software project ("version zero") built in Microsoft Project for the Project Management course of my Master's in Software Engineering at USTHB. It covers the work breakdown structure, durations, dependencies, resources, milestones and the critical path.

The plan itself is in French.

## 📊 Gantt Chart

![Gantt chart of the project](docs/gantt.png)

Red tasks are on the critical path, blue tasks have slack, and grey arrows show the dependencies. Each task shows its team, with the number of people when there is more than one. The chart was generated from the data in the `.mpp` file.

## 🗂️ Overview

| | |
|---|---|
| **Duration** | 380 working days, from 3 January 2027 to 22 June 2028 |
| **Workload** | 1,040 person-days |
| **Structure** | 6 phases, 25 tasks and milestones |
| **Resources** | 6 teams |
| **Calendar** | Algerian working week, Sunday to Thursday |

## 🧱 Work Breakdown Structure

| Phase | Duration | Dates | Team |
|-------|----------|-------|------|
| 1. Project planning | 120 days | Jan 2027 – Jun 2027 | Planning |
| 2. Design | 240 days | Jan 2027 – Dec 2027 | Engineering office |
| 3. Tools setup | 100 days | Dec 2027 – Apr 2028 | Purchasing |
| 4. Feasibility study | 60 days | Dec 2027 – Mar 2028 | Quality |
| 5. Software deployment (version zero) | 40 days | Mar 2028 – Apr 2028 | Logistics |
| 6. Software quality control | 40 days | Apr 2028 – Jun 2028 | Quality, Methods |

**Milestones:** project start, final execution schedule delivered, design file approved by the client, feasibility results available, and version zero delivered.

## 🔗 Dependencies and Critical Path

- Design runs from requirements to architecture, then detailed module design and database design in parallel, and finally the design file.
- Once the design file is approved, tools setup starts, and the feasibility study starts at the same time (start-to-start link).
- Deployment waits for both the approved design file and the feasibility results.
- Quality control starts when the environment is installed and version zero is in place.
- **Critical path:** Design → Tools setup and Feasibility study → Deployment → Quality control → Delivery.
- **Project planning** is not on the critical path: it has 260 days of slack, because it runs alongside the design phase.

## 🔍 Schedule Review

I recomputed the critical path with a short Python script ([`analysis/critical_path.py`](analysis/critical_path.py), forward and backward pass on an [MPXJ](https://www.mpxj.org) export of the `.mpp`). All 25 tasks and milestones match Microsoft Project: 380 days, same slack, same critical tasks. The review still found three problems in the plan itself:

| Problem | Effect | Fix |
|---------|--------|-----|
| The milestone "Planning d'exécution final livré" is linked only to the end of the project | The planning phase shows 260 days of slack: the schedule could be delivered after the work it schedules | Link it to task 3.1. Slack drops to 120 days, the project still lasts 380 days |
| The engineering office (2 people, 200%) is needed at 300% while tasks 2.3 and 2.4 run in parallel (80 days) | The dates assume a third person who does not exist | Do 2.4 after 2.3 (460 days), or add a third person for those 80 days (no delay) |
| The calendar has the fixed holidays but not the religious ones (Eid al-Fitr, Eid al-Adha, Awal Muharram, Achoura, Mawlid) | About 10 of them fall on working days | The end moves from 22 June 2028 to 9 July 2028 (estimated dates), or 29 October 2028 with levelling |

The `.mpp` file is still the version submitted for the course. The full write-up is in the article [260 days of slack is a bug](https://adelmerad.github.io/blog-project-planning.html).

## 🚀 How to Open

Open `projet-logiciel-version-zero.mpp` with **Microsoft Project**. Without it, you can view the file with free viewers such as ProjectLibre.

## 👤 Author

**Adel Merad** — [GitHub](https://github.com/adelmerad)
