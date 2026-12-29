<picture>
  <source media="(max-width: 600px)" srcset="./assets/routes-small.svg">
  <img src="./assets/routes.svg" width="100%" alt="Om Shripad Kapale · Backend developer · Google Summer of Code 2026 at PEcAn">
</picture>
<p align="center"><img src="https://readme-typing-svg.demolab.com?font=Fira+Code&amp;size=20&amp;duration=3000&amp;pause=1000&amp;color=5BE2D1&amp;center=true&amp;vCenter=true&amp;width=700&amp;lines=Python+%2B+FastAPI+%7C+Java+%2B+Spring+Boot;Open+source+%7C+GSoC+2026;From+transit+routes+to+ecological+models" alt="Python and FastAPI, Java and Spring Boot, open source, and GSoC 2026" /></p>
<p align="center"><img src="https://skillicons.dev/icons?i=python,fastapi,java,spring,postgres,docker,git,github&amp;theme=dark" alt="Python, FastAPI, Java, Spring, PostgreSQL, Docker, Git and GitHub" /></p>

<p align="center">
  <a href="https://omkar2533.netlify.app/"><strong>Portfolio</strong></a> &nbsp; · &nbsp;
  <a href="https://www.linkedin.com/in/om-kapale-b861a228a">LinkedIn</a> &nbsp; · &nbsp;
  <a href="mailto:omshripadkapale@gmail.com">Email</a> &nbsp; · &nbsp;
  <a href="https://leetcode.com/u/omiii_/">LeetCode</a>
</p>

I build backends with **Python (FastAPI)** and **Java (Spring Boot)**. My recent work ranges from planning bus transfers in my home city to making ecological models easier to test.

I’m finishing my B.Tech in Computer Science at CSMSS in 2027. I’m open to **backend internships and new grad roles**.

## Google Summer of Code 2026 · [PEcAn](https://summerofcode.withgoogle.com/programs/2026/projects/ji7y6Llg)

One function in PEcAn saved its results in `samples.Rdata`. The next step had to know where to find that file, even when both ran in the same R session.

I completed a 350-hour project to make this workflow easier to test. I changed the pipeline to [pass samples in memory](https://github.com/PecanProject/pecan/pull/4042) while keeping the file available for older workflows. I also [combined two configuration writers](https://github.com/PecanProject/pecan/pull/4066) and [tested the full path](https://github.com/PecanProject/pecan/pull/4023) from plant traits to parameter samples.

**[Read my final report ↗](https://dev.to/omkarrr2533/the-summer-i-deleted-700-lines-and-called-it-my-best-work-1llh)** &nbsp; · &nbsp; [All my merged PEcAn PRs](https://github.com/PecanProject/pecan/pulls?q=is%3Apr+is%3Amerged+author%3Aomkarrr2533)

## Projects.

### [CityBus Tracker](https://github.com/omkarrr2533/Complete-Bus-Tracking-System-Web-Application-) · Aurangabad

Drivers share GPS updates over [WebSockets](https://github.com/omkarrr2533/Complete-Bus-Tracking-System-Web-Application-/blob/main/citybus/tracking.py). My [journey planner](https://github.com/omkarrr2533/Complete-Bus-Tracking-System-Web-Application-/blob/main/citybus/planner.py) uses Dijkstra’s algorithm to compare riding, walking and waiting times. On the sample network, a trip from **API Corner to Sutgirni Chowk** switches buses at Seven Hills Signal.

`Python` `FastAPI` `SQLAlchemy` `WebSockets` 

### [APIx](https://github.com/omkarrr2533/APIx) · Airfare price index for India

For Smart India Hackathon 2026, I built an [index engine](https://github.com/omkarrr2533/APIx/tree/main/packages/index_engine/apix_index_engine) that compares fares across six booking windows. The demo uses synthetic quotes for 50 routes. Run [`make verify`](https://github.com/omkarrr2533/APIx/blob/main/Makefile) to rebuild the index from the same seed and check that the result matches byte for byte.

`Python` `FastAPI` `PostgreSQL` `React` `Docker`

<details>
<summary><strong>More open source work</strong> · Apicurio, Zulip, FreeCAD and JabRef</summary>

- **[Apicurio Registry](https://github.com/Apicurio/apicurio-registry/pull/9399)** · Fixed a Java ZIP stream leak when an export fails.
- **[Zulip](https://github.com/zulip/zulip/pull/37537)** · Fixed emoji rendering in organization descriptions on the sign-in and registration pages.
- **[FreeCAD](https://github.com/FreeCAD/AddonManager/pull/308)** · Fixed how the Addon Manager detects updated Python packages under Flatpak.
- **[JabRef](https://github.com/JabRef/jabref/pull/14474)** · Added support for importing papers from arXiv HTML links.

</details>

## GitHub trophies

<picture>
  <source media="(max-width: 600px)" srcset="./assets/trophies-small.svg">
  <img width="100%" src="./assets/trophies.svg" alt="My public GitHub trophies for merged pull requests, external merges, reviews and CityBus stars. Links to all four metrics follow.">
</picture>

<details>
<summary>What the trophies count</summary>

- [Merged PRs](https://github.com/search?q=is%3Apr+is%3Apublic+is%3Amerged+author%3Aomkarrr2533&type=pullrequests) includes all my public pull requests that were merged.
- [External merges](https://github.com/search?q=is%3Apr+is%3Apublic+is%3Amerged+author%3Aomkarrr2533+-user%3Aomkarrr2533&type=pullrequests) counts the subset merged in repositories owned by others.
- [PRs reviewed](https://github.com/search?q=is%3Apr+is%3Apublic+reviewed-by%3Aomkarrr2533+-author%3Aomkarrr2533&type=pullrequests) counts distinct public pull requests I reviewed for other authors.
- [CityBus stars](https://github.com/omkarrr2533/Complete-Bus-Tracking-System-Web-Application-/stargazers) shows the current star count for CityBus Tracker.

[Python generator](./.github/refresh.py) · [Weekly refresh](./.github/workflows/trophies.yml)

</details>

<!-- daily-readme-refresh  -->
