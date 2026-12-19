<div align="center">

<a href="https://lucifer01430.github.io/Portfolio" target="_blank" rel="noopener noreferrer">
  <img src="./assets/harsh-lanyard.svg" width="100%" alt="Harsh Pandey’s portfolio — business websites, custom web apps, SaaS platforms, CRM dashboards, redesigns, on-page SEO and hosting setup" />
</a>

<p>
  <img src="./assets/intro.svg" width="460" alt="Responsive interfaces, Django and PHP backends, Linux VPS deployments" />
</p>

I'm **Harsh Pandey**, a full stack web developer with **3+ years** of client experience.<br />
I build SaaS products with **Next.js and TypeScript**, develop **Django and PHP** apps, and deploy on **Linux**.

<a href="https://lucifer01430.github.io/Portfolio" target="_blank" rel="noopener noreferrer"><strong>Portfolio ↗</strong></a> · <a href="https://www.linkedin.com/in/harshpandey0143/" target="_blank" rel="noopener noreferrer"><strong>LinkedIn ↗</strong></a> · <a href="./examples/send_once.py" target="_blank" rel="noopener noreferrer"><strong>Python demo ↗</strong></a>

</div>

## <img src="./assets/projects.svg" width="27" align="center" alt="" /> Featured projects

| Project | What I built |
| :--- | :--- |
| <a href="https://gympulse.cloud/" target="_blank" rel="noopener noreferrer"><strong>GymPulse</strong></a><br />Early access | A multi-tenant SaaS app for gym owners to manage memberships, check-ins and payments across branches.<br />`TypeScript` `Next.js` `React` `PostgreSQL` |
| <a href="https://stackshooter.com/smart-hub/" target="_blank" rel="noopener noreferrer"><strong>SmartHub</strong></a><br />Live | A free business page builder for <a href="https://stackshooter.com/" target="_blank" rel="noopener noreferrer">StackShooter</a>, my web studio. Paid plans add five themes, digital business cards, short links and custom QR codes.<br />`Python` `Django` `SQLite` `JavaScript` |
| <a href="https://stackstay.stackshooter.com/" target="_blank" rel="noopener noreferrer"><strong>StackStay</strong></a><br />Frontend demo | A prototype for PG and hostel owners to explore rent collection, attendance and meal plans.<br />`HTML` `CSS` `JavaScript` |

**Team project · <a href="https://theaviyaan.com/" target="_blank" rel="noopener noreferrer">The Aviyaan ↗</a>**<br />
I customised a purchased theme for the resort, built its blog management system in Django and now help maintain the backend.

<details>
<summary><b>More client work and tools</b></summary>

- **<a href="https://venues.theaviyaan.com/" target="_blank" rel="noopener noreferrer">Aviyaan Showcase</a>** — I worked on the frontend for the resort’s venue gallery.
- **<a href="https://spmnc.in/" target="_blank" rel="noopener noreferrer">SPM Nursing</a>, <a href="https://www.spmhospitals.in/" target="_blank" rel="noopener noreferrer">SPM Hospitals</a> and <a href="https://www.shriklshastrisamaraksansthan.com/" target="_blank" rel="noopener noreferrer">KLS</a>** — I updated existing interfaces, improved page titles and metadata for search, and tested data entry alongside the backend developer.
- **QR Management Suite** — I built a PHP tool for creating QR codes that link to PDFs and web pages. Access requires a login.

</details>

“Works on my machine” is a great start. Unfortunately, my laptop has a lid, and sometimes I close it.

That’s why I stay involved through launch. I handle the interface, backend and database, then set up hosting, DNS, SSL and email so clients can use the app on their own domain.

## <img src="./assets/build.svg" width="27" align="center" alt="" /> Two clicks, one message

You send a message. The server saves it, but your connection drops before the confirmation arrives. You tap **Send** again. Should your one complaint about a broken button turn into two support requests?

<p><img src="./assets/send.svg" width="100%" alt="A form submission is validated and saved before the browser gets a confirmation." /></p>

<details>
<summary><b>Would disabling the button fix it?</b></summary>

It helps with rapid clicks. It can’t tell the server whether a retry is a new message.

I’d give each submission an ID and reuse it on retries. A unique database key lets the server recognise a repeat and confirm the original save. A new submission gets a fresh ID, even if the text is identical.

</details>

<details>
<summary><b>Try the Python and SQLite demo</b></summary>

Run this from the repository root with Python 3. The database lives in memory, so there’s nothing to install or clean up.

```sh
python3 examples/send_once.py
```

```text
First click: saved
Retry: already saved
Messages in the database: 1
```

Try changing the second request ID to `request-02`. You’ll get two saved messages.

</details>

<a href="./examples/send_once.py" target="_blank" rel="noopener noreferrer">Source code →</a> &nbsp; · &nbsp; <a href="https://github.com/lucifer01430?tab=repositories" target="_blank" rel="noopener noreferrer">All repositories →</a>

<div align="center">

## <img src="./assets/stack.svg" width="27" align="center" alt="" /> Tech stack

<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=py%2Cdjango%2Cphp%2Cmysql%2Csqlite%2Clinux%2Cgit%2Chtml%2Ccss%2Cjs%2Cbootstrap%2Cjquery%2Cgithub%2Cvscode&amp;perline=7&amp;theme=dark" />
  <img src="https://skillicons.dev/icons?i=py%2Cdjango%2Cphp%2Cmysql%2Csqlite%2Clinux%2Cgit%2Chtml%2Ccss%2Cjs%2Cbootstrap%2Cjquery%2Cgithub%2Cvscode&amp;perline=7&amp;theme=light" width="450" alt="Python, Django, PHP, MySQL, SQLite, Linux, Git, HTML, CSS, JavaScript, Bootstrap, jQuery, GitHub and VS Code" />
</picture><br />
<img src="./assets/toolkit.svg" width="450" alt="Hostinger, KVM, cPanel, C, Apache NetBeans, Antigravity and Canva" /><br />
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=ts%2Cnextjs%2Creact%2Cpostgres&amp;theme=dark" />
  <img src="https://skillicons.dev/icons?i=ts%2Cnextjs%2Creact%2Cpostgres&amp;theme=light" width="253" alt="TypeScript, Next.js, React and PostgreSQL" />
</picture>
</p>

## <img src="./assets/activity.svg" width="27" align="center" alt="" /> GitHub stats & contribution activity

<p>
  <img src="https://github-readme-stats.vercel.app/api?username=lucifer01430&amp;hide=commits%2Ccontribs&amp;show_icons=true&amp;disable_animations=true&amp;custom_title=Harsh%20Pandey%20%C2%B7%20GitHub&amp;bg_color=ffffff&amp;title_color=204ed4&amp;icon_color=2457ed&amp;ring_color=ff9021&amp;text_color=192c51&amp;border_color=cdddf9&amp;border_radius=14&amp;line_height=38" alt="Harsh Pandey’s GitHub stars, pull requests, issues and rank" width="396" />
  <img src="https://streak-stats.demolab.com/?user=lucifer01430&amp;background=ffffff&amp;ring=2457ED&amp;fire=FF9021&amp;currStreakNum=192C51&amp;currStreakLabel=204ED4&amp;sideNums=192C51&amp;sideLabels=204ED4&amp;dates=465A80&amp;border=CDDDF9&amp;border_radius=14&amp;disable_animations=true" alt="All-time contributions, current streak and longest streak" width="420" />
</p>

<a href="https://github.com/lucifer01430?tab=overview#js-contribution-activity-description" target="_blank" rel="noopener noreferrer"><img src="https://raw.githubusercontent.com/lucifer01430/lucifer01430/profile-stats/contributions.svg" width="100%" alt="Verified calendar-year GitHub contributions and monthly activity" /></a>

<details>
<summary>Most used languages</summary>
<p>
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=lucifer01430&amp;layout=compact&amp;custom_title=Most%20used%20languages&amp;disable_animations=true&amp;bg_color=ffffff&amp;title_color=204ed4&amp;text_color=192c51&amp;border_color=cdddf9&amp;border_radius=14&amp;card_width=320" alt="Most used languages in my public repositories" width="378" />
</p>
</details>

<!-- Generated by .github/workflows/snake.yaml on the output branch. -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/lucifer01430/lucifer01430/output/github-contribution-grid-snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/lucifer01430/lucifer01430/output/github-contribution-grid-snake.svg" width="100%" alt="Animated snake following my GitHub contributions" />
</picture>

## <img src="./assets/connect.svg" width="27" align="center" alt="" /> Let's connect

Have a role or a web project in mind? <a href="mailto:harshpandeylucifer@gmail.com" target="_blank" rel="noopener noreferrer">Send me a note</a>.<br />
I also make videos on YouTube as **@sastadeveloper0143**.

<p>
  <a href="https://lucifer01430.github.io/Portfolio" target="_blank" rel="noopener noreferrer"><img src="https://img.shields.io/badge/Portfolio-View%20work-2457ed?style=for-the-badge&amp;logo=googlechrome&amp;logoColor=white&amp;labelColor=142858" alt="Portfolio — View work" /></a>
  <a href="https://www.linkedin.com/in/harshpandey0143/" target="_blank" rel="noopener noreferrer"><img src="https://img.shields.io/badge/LinkedIn-Harsh%20Pandey-0967b9?style=for-the-badge&amp;labelColor=142858" alt="LinkedIn — Harsh Pandey" /></a>
  <a href="mailto:harshpandeylucifer@gmail.com" target="_blank" rel="noopener noreferrer"><img src="https://img.shields.io/badge/Email-HarshPandeyLucifer%40gmail.com-007967?style=for-the-badge&amp;logo=gmail&amp;logoColor=white&amp;labelColor=142858" alt="Email — harshpandeylucifer@gmail.com" /></a>
  <br />
  <a href="https://www.youtube.com/@sastadeveloper0143" target="_blank" rel="noopener noreferrer"><img src="https://img.shields.io/badge/YouTube-SastaDeveloper0143-c82936?style=for-the-badge&amp;logo=youtube&amp;logoColor=white&amp;labelColor=142858" alt="YouTube — @sastadeveloper0143" /></a>
  <a href="https://www.instagram.com/sasta_developer0143" target="_blank" rel="noopener noreferrer"><img src="https://img.shields.io/badge/Instagram-sasta__developer0143-833bb0?style=for-the-badge&amp;logo=instagram&amp;logoColor=white&amp;labelColor=142858" alt="Instagram — @sasta_developer0143" /></a>
</p>

<p>
  <img src="https://komarev.com/ghpvc/?username=lucifer01430&amp;label=Profile%20views&amp;color=2457ed&amp;style=for-the-badge" alt="Profile views" />
  <a href="https://github.com/lucifer01430?tab=followers" target="_blank" rel="noopener noreferrer"><img src="https://img.shields.io/github/followers/lucifer01430?style=for-the-badge&amp;color=2457ed&amp;labelColor=142858" alt="GitHub followers" /></a>
  <a href="https://github.com/lucifer01430?tab=repositories&amp;sort=stargazers" target="_blank" rel="noopener noreferrer"><img src="https://img.shields.io/github/stars/lucifer01430?style=for-the-badge&amp;color=ff982b&amp;labelColor=142858" alt="Stars earned across public repositories" /></a>
</p>

*From localhost to your domain.* &nbsp; <a href="https://lucifer01430.github.io/Portfolio" target="_blank" rel="noopener noreferrer">Harsh Pandey ↗</a>

<img src="./assets/wave.svg" width="100%" alt="" />

</div>
