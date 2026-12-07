<h1 align="center">eyversq.github.io</h1>

<p align="center">
  Personal portfolio of Eyver Gómez, a design-driven software engineer.
</p>

<p align="center">
  <a href="https://eyver.my/"><b>Live site</b></a> ·
  <sub>English · <a href="README-ES.md">Español</a></sub>
</p>

<p align="center">
  <img src="./assets/screenshots/home.png" alt="Portfolio home" width="900">
</p>

<p align="center">
  <img src="./assets/screenshots/work.jpg" alt="Work: Good Lift" width="900">
</p>

<p align="center">
  <img src="./assets/screenshots/contact.png" alt="Contact form" width="445">
</p>

## Overview

A single static page written in plain HTML, CSS and JavaScript, with no build step. Each section opens as an expandable row and has its own clean URL (`/good-lift`, `/about`, `/skills`, `/contact`). The page opens in English, and the ES/EN switch remembers the visitor's choice.

| Section | Route |
| :-- | :-- |
| Work: Good Lift | `/good-lift` |
| About me | `/about` |
| Experience | `/experience` |
| Education | `/education` |
| Skills | `/skills` |
| Credentials | `/certificates` |
| Contact | `/contact` |

GitHub Pages serves a copy of `index.html` from each route folder, and `404.html` covers any other path.

## Run it locally

On Windows, double-click **`start.bat`**. It serves the folder at `http://127.0.0.1:5500/` and opens it in your browser. It uses Python if it is installed and falls back to Node.js.

On any system:

```sh
git clone https://github.com/eyversq/eyversq.github.io.git
cd eyversq.github.io
python -m http.server 5500
```

## Deployment

The repository is published with GitHub Pages from the `main` branch. Every push updates the site.
