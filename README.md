<div align="center">

### Data engineer · 3D vision research

I build data systems from scratch (collection, storage, APIs, deployment) and put them into real use.<br>
2 years 5 months in industry · Master's at Kyushu Institute of Technology, graduating March 2027 · Business-level Japanese

<a href="https://zoocasso.github.io"><img src="https://img.shields.io/badge/Portfolio-zoocasso.github.io-C9A45C?style=flat-square&logo=GitHubPages&logoColor=black"/></a>
<a href="https://github.com/zoocasso/zoocasso/blob/main/cv_hyeongjulee.pdf"><img src="https://img.shields.io/badge/CV-PDF-57606A?style=flat-square"/></a>
<a href="mailto:zoocasso1590@gmail.com"><img src="https://img.shields.io/badge/Email-zoocasso1590%40gmail.com-EA4335?style=flat-square&logo=Gmail&logoColor=white"/></a>
<a href="https://www.linkedin.com/in/hyeongju-lee-749542334"><img src="https://img.shields.io/badge/LinkedIn-Hyeongju_Lee-0A66C2?style=flat-square&logo=LinkedIn&logoColor=white"/></a>

</div>

### What I have built

- **Data platform for KISTI** · 2022–24<br>
  As the contractor's **sole data engineer**: crawlers and public procurement APIs into a central MySQL, three analysis models, and a FastAPI service with admin pages for KISTI researchers. The project led to a full-scale follow-on contract. [Write-up](https://zoocasso.github.io/en/work/kisti/)
- **Dataset program for joint research with Hitachi** · 2025–<br>
  Rebuilt from scratch: multi-camera machine-vision capture, measurement and preprocessing in one Python pipeline, run from a GUI without a developer. **Deployed on site in the Netherlands** (2026). [Write-up](https://zoocasso.github.io/en/work/hitachi/)
- **Live game server** · 2023–24<br>
  Server, database and security for a community rhythm game: **about 2,000 players online at update-day peaks**, about 300 on average. FastAPI in Docker on AWS EC2, MySQL on RDS, Cloudflare WAF. [Code](https://github.com/zoocasso/rhythm-game-server) · [Write-up](https://zoocasso.github.io/en/work/game-server/)
- **Genomic variant reports** · 2022–23<br>
  Raw sequencing reads to variant calls, joined to **four public databases** in SQL to show risk and evidence. FastAPI, deployed with Docker through a registry I set up. [Code](https://github.com/zoocasso/bio_fastapi) · [Write-up](https://zoocasso.github.io/en/work/genomics/)

| Collect | Store | Process | Serve | Operate |
|:--|:--|:--|:--|:--|
| `Selenium` `BeautifulSoup` `REST APIs` `PySpin` | `MySQL` `AWS RDS` `SQLAlchemy` | `SQL` `pandas` `scikit-learn` `OpenCV` | `FastAPI` `Java Spring` `PyQt` | `Docker` `Harbor` `AWS EC2` `Cloudflare` `Linux` |

### Research: 3D vision from a single lens-array photo

Training-free methods that make 3D reconstruction from one lens-array photo sharper and faster.<br>
**4 first-author papers · ICMV 2026 Best Poster Award** · Rotary Yoneyama Memorial Scholarship (2026)

<table>
<tr>
<td width="50%" valign="top">
<a href="https://zoocasso.github.io/en/research/lens-array/"><img src="docs/realtime-refocus.gif" width="100%" alt="One lens-array photo of a street: focus moves from a person to a stop sign to cars, then a box and a relative depth value appear on each object"></a><br>
<b>Real-time object depth</b><br>
Finds objects and estimates each one's relative depth in real time on a desktop GPU, from preprocessed lens-array images. Master's thesis, in preparation.
</td>
<td width="50%" valign="top">
<a href="https://zoocasso.github.io/en/research/enhancement/"><img src="docs/enhance-before-after.gif" width="100%" alt="A nearly black low-light photo of a person in a lab turns into a clear, well-lit result"></a><br>
<b>Low-light &amp; fog enhancement</b><br>
My own method that makes dark or foggy images clear.
</td>
</tr>
</table>

**Try it:** [refocus a lens-array photo in your browser →](https://zoocasso.github.io/en/research/lab/)

<details>
<summary><b>Papers</b>: 4 international conferences, all first author</summary>
<br>

| Venue | Paper | |
|:--|:--|:--|
| **ICMV 2026** · Budapest | Angular-to-Spatial Information Redistribution via Ray-based Inverse Mapping | **Best Poster Award** · [code](https://github.com/zoocasso/ray-based-inverse-mapping) |
| **ICCAS 2026** · Sapporo | Virtual Lens Array Synthesis from Multi-View Images via iRIM | Poster · [code](https://github.com/zoocasso/ray-based-inverse-mapping) |
| **ITC-CSCC 2026** · Bangkok | Accelerated Origin Point Optimization for Volumetric Computational Reconstruction | Oral · [code](https://github.com/zoocasso/origin-point-optimization-vcr) |
| **ITC-CSCC 2025** · Seoul | Image Enhancement of Volumetric Computational Reconstruction Using Origin Point Optimization | Poster · [code](https://github.com/zoocasso/origin-point-optimization-vcr) |

</details>

<sub>Research tools: Python, PyTorch, NumPy, CuPy, OpenCV, C++ · Images: Stanford Lytro Light Field Archive (Raj et al., 2016) · SI-HDR (Hanji et al., SIGGRAPH 2022, CC BY 4.0)</sub>
