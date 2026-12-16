<div align="center">

### Data & Backend Engineer · 3D Vision Researcher

I am Hyeongju Lee (**[CV](https://github.com/zoocasso/zoocasso/blob/main/cv_hyeongjulee.pdf)**), a data & backend engineer with 29 months of industry experience, now researching 3D vision as a master's student at Kyushu Institute of Technology.<br>
I build data pipelines end to end, from collection to serving, and turn research methods into working code.<br>
Graduating with a master's in March 2027.<br>
Project write-ups are on <b><a href="https://zoocasso.github.io">zoocasso.github.io</a></b>; the code is here.

<br>

<a href="mailto:zoocasso1590@gmail.com"><img src="https://img.shields.io/badge/Email-zoocasso1590%40gmail.com-EA4335?style=flat-square&logo=Gmail&logoColor=white"/></a>
<a href="https://www.linkedin.com/in/hyeongju-lee-749542334"><img src="https://img.shields.io/badge/LinkedIn-Hyeongju_Lee-0A66C2?style=flat-square&logo=LinkedIn&logoColor=white"/></a>
<a href="https://zoocasso.github.io"><img src="https://img.shields.io/badge/Portfolio-zoocasso.github.io-C9A45C?style=flat-square&logo=GitHubPages&logoColor=black"/></a>

</div>

<br>

**Data & backend** · from sources to operations

<a href="https://zoocasso.github.io/en/#work"><img src="docs/data-path.png" alt="The path data takes, and the tools I have used at each stage: sources, collection, storage, processing, serving and operations, with the tools under each stage. Main languages: Python and SQL" width="100%"></a>

The systems I built follow this path; on my site each one is drawn stage by stage, with my own part marked.

<br>

**Research** · a lens array lab in the browser

<a href="https://zoocasso.github.io/en/research/lab/"><img src="docs/research-lab.webp" alt="Lens array lab on my site: clicking the plant, then the sign, refocuses one lens array photo on each, and the graph marks the distance where the 64 views line up best" width="100%"></a>

One lens array photo, refocused wherever you click: the lab finds the distance where its 64 views line up best. My RIM method (ICMV 2026 Best Poster Award) raises the resolution of these views.

<br>

**Research** · real-time detection and relative depth on preprocessed lens-array images (master's thesis, in preparation)

<img src="docs/realtime-refocus.gif" alt="A real Lytro frame refocused at the near person, the stop sign and the far cars, then the result: a box and a relative depth value for each detected object" width="100%">

Detect once on a preprocessed lens-array image, then refocus only inside each box on a desktop GPU, finding objects and the relative depth of each in real time. Scene: Stanford Lytro Light Field Archive, occlusions_25 (Raj et al., 2016).

<br>

**Research** · image enhancement for low-light and hazy scenes (an algorithm I developed)

<img src="docs/enhance-before-after.gif" alt="A dark indoor photo from a public dataset, shown as input and then as the result, which is clear" width="100%">

Photos taken in the dark or in haze are made clear one image at a time; below, a dark photo from a public dataset. Data: SI-HDR (Hanji et al., SIGGRAPH 2022, CC BY 4.0).

<br>

## Highlights

- **Data & backend, Vision Inside (2022–2024):** collection, storage and serving for a KISTI-commissioned R&D platform, with models 3–5, which I built and put into production; and the pipeline, backend and frontend of a genomic report system.
- **Research, Kyushu Institute of Technology (2025–):** training-free light-field / integral-imaging reconstruction with 4 first-author conference papers (ICMV 2026 Best Poster Award), and an image-data pipeline for joint research with Hitachi, deployed on site in the Netherlands.
- **Master's thesis (in preparation):** desktop-GPU pipeline that finds objects and the relative depth of each in real time from preprocessed lens-array images.
- **Image enhancement:** developed an image-enhancement algorithm for low-light and hazy scenes.
- **Side project:** owned the server, database and security of a community rhythm game on AWS behind Cloudflare, and ran it as a live service through traffic surges on update days.
- **Scholarship:** Rotary Yoneyama Memorial Foundation Scholar (2026), selected through a Japanese-language interview.

<br>

## Featured Projects

| Project | What it is | Stack | Write-up |
| :--- | :--- | :--- | :---: |
| KISTI data platform (company code, not public) | Collection, loading and serving for a KISTI public R&D platform: data from a distributed crawling farm of laptops, model batches and a FastAPI admin interface; DB schema, backend integration and frontend wiring for the Java Spring prototype web app | Python, Selenium, MySQL, FastAPI, Java Spring, KeyBERT | [details](https://zoocasso.github.io/en/work/kisti/) |
| Image-data pipeline, joint research with Hitachi (lab code, not public) | Written from scratch: machine-vision camera control (Spinnaker SDK / PySpin), capture, dataset preprocessing and a PyQt GUI for non-developer researchers; deployed on site in the Netherlands (Sep–Oct 2026) | Python, PySpin, PyQt | [details](https://zoocasso.github.io/en/work/hitachi/) |
| [bio_fastapi](https://github.com/zoocasso/bio_fastapi) | Genomic variant annotation & risk reports: genotypes joined to public references in four SQL stages; JSON API and HTML viewer, tested on SQLite and MySQL 8.0/8.4 (Vision Inside, 2022–2023) | FastAPI, SQLAlchemy, MySQL, Docker | [details](https://zoocasso.github.io/en/work/genomics/) |
| [ray-based-inverse-mapping](https://github.com/zoocasso/ray-based-inverse-mapping) | Code for my ICMV 2026 (Best Poster Award) and ICCAS 2026 papers: lens array images rearranged into views without interpolation (RIM), improving reconstruction quality and detection in the paper's experiments, and its inverse synthesizing the elemental images of any virtual lens array (iRIM); 13 tests | Python, NumPy, OpenCV, Blender | [details](https://zoocasso.github.io/en/research/lens-array/#papers) |
| [origin-point-optimization-vcr](https://github.com/zoocasso/origin-point-optimization-vcr) | Code for my ITC-CSCC 2025/2026 papers: origin point computed from camera parameters, cutting processing time sharply with the same image quality in the paper's experiments | Python, NumPy, CuPy | [details](https://zoocasso.github.io/en/research/lens-array/#papers) |
| [depth-estimation-using-vcr-algorithm-matlab](https://github.com/zoocasso/depth-estimation-using-vcr-algorithm-matlab) | 2022 course project where the research started: object depth from integral images, VCR at candidate depths + FFT correlation filters; tested in Octave | MATLAB, Octave | – |
| [realtime-vision-xr-device](https://github.com/zoocasso/realtime-vision-xr-device) | Fog removal and low-light recovery on an XR headset, 2024 XR Device Content Makerthon (team 3DOS: owned all development and the stage demo; slides) | C++, OpenCV, Unity | – |
| [rhythm-game-server](https://github.com/zoocasso/rhythm-game-server) | Play-log ingestion API of a community rhythm game (2023–2024): owned the server, database and security and ran it as a live service through traffic surges on update days; the code here adds transactions, input validation, tests and CI | FastAPI, SQLAlchemy, MySQL, Docker, AWS, Cloudflare | [details](https://zoocasso.github.io/en/work/game-server/) |

<br>

## Publications & Research

Write-up on the site: [RIM, iRIM and origin point optimization](https://zoocasso.github.io/en/research/lens-array/#papers)<br>
Code: [RIM and iRIM](https://github.com/zoocasso/ray-based-inverse-mapping) · [Origin point optimization](https://github.com/zoocasso/origin-point-optimization-vcr)

| Status | Venue | Paper Title |
| :---: | :--- | :--- |
| **In preparation** | **Master's thesis** | Real-Time Object Detection and Depth Estimation From Integral Images (working title) |
| **Best Poster Award** | **ICMV 2026** | Angular-to-Spatial Information Redistribution via Ray-based Inverse Mapping |
| **Presented (poster)** | **ICCAS 2026** | Virtual Lens Array Synthesis from Multi-View Images via iRIM |
| **Presented (oral)** | **ITC-CSCC 2026** | Accelerated Origin Point Optimization for Volumetric Computational Reconstruction |
| **Presented (poster)** | **ITC-CSCC 2025** | Image Enhancement of Volumetric Computational Reconstruction Using Origin Point Optimization |

<br>

## Tech Stack

The data & backend tools are in the picture at the top. For research:

<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=PyTorch&logoColor=white"/> <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=OpenCV&logoColor=white"/> <img src="https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=NumPy&logoColor=white"/> <img src="https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white"/>
