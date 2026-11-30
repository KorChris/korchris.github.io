# MkDocs로 나만의 기술 블로그 & 포트폴리오 만들기

**Date:** 2026-11-30 | **Categories:** Blog, MkDocs | **Tags:** MkDocs, Material, GitHub Pages, GitHub Actions

블로그나 `portfolio`를 처음 시작할 때 가장 막막한 점은 **어디서부터 어떻게 `file`을 쌓아가야 하는지**와 **어떤 `theme`와 `layout`을 골라야 내 마음에 들지** 감이 안 온다는 것이다. 

처음부터 복잡한 구조나 다른 `site`의 결과물을 억지로 따라 하기보다, 

**작은 뼈대 위에 `.md` `post`를 하나씩 쌓아가면서 내 취향에 맞게 `theme`와 `style`을 다듬는 방식**이 훨씬 수월하다.

기존에는 Node.js 기반 **Hexo**로 정적 `site`를 생성해 `repository`에 올리는 방식을 썼다. 

시간이 지나면서 `Node.js` 버전이나 `npm` `package`·`theme` 의존성이 꼬이거나, 로컬에서 `build`한 정적 결과물을 통째로 밀어 넣는 과정이 번거롭게 느껴져 **MkDocs + Material for MkDocs + GitHub Actions** 구조로 전환했다. 

기존 Hexo 작업물은 별도 백업 `folder`에 안전하게 보관한 뒤, `source/_posts/` 아래의 원본 `.md` 글과 `source/images/` 이미지 자산을 새 `docs/` 구조로 옮겨 복원했다. 

————

처음 시작하는 사람이라면 이런 이전 과정 없이 빈 `docs/` `folder`에 `.md` `file`을 하나씩 쌓아가며 출발하면 된다.

이 글에서는 처음 시작하는 사람 기준으로 `.md` 문서를 쌓아가는 흐름과 함께, 대표적인 `theme` 및 정적 `site` generator 스타일(문서/노트형, 사이드바 매뉴얼형, 블로그 피드·`portfolio`형)의 특징과 화면 구성을 정리한다.

## 1. 프로젝트 구조와 `.md` 글을 쌓아가는 기본 흐름

MkDocs는 원본 Markdown(`.md`)과 설정 `file`만 `repository`에 올리면, GitHub Actions가 자동으로 `webpage`를 `build`해 `deploy`해 준다.

처음 시작할 때는 거창한 분류 `folder`를 미리 만들기보다 아래처럼 단순한 구조로 출발하는 것이 좋다.

```
my-blog/
 ├── mkdocs.yml                  # site 이름, theme, palette, nav, markdown_extensions 설정
 ├── docs/                       # 실제 webpage가 되는 Markdown(.md)과 image folder
 │    ├── index.md               # 첫 화면 (Home / Posts 피드)
 │    ├── about.md               # 소개 page
 │    ├── projects/              # project 정리 문서
 │    ├── posts/                 # 새로 쓰는 글(.md)을 하나씩 쌓는 folder
 │    └── stylesheets/extra.css  # custom CSS style
 ├── overrides/main.html         # header·modal·<head> 영역 확장 (선택)
 └── .github/workflows/
      └── deploy.yml             # git push 시 자동 build 및 GitHub Pages deploy 설정
```

새 `post`를 쌓아가는 실제 흐름은 다음과 같다.

1. `docs/posts/` 아래에 날짜와 주제가 담긴 `.md` `file`을 만든다.

   ```
   mkdir -p docs/posts
   
   cat << 'EOF' > docs/posts/2026-12-01-first-post.md
   # 첫 번째 정리 노트
   
   **Date:** 2026-12-01 | **Tags:** Notes, Markdown
   
   오늘부터 배운 내용과 실습 기록을 `.md` `file`로 하나씩 남겨 본다.
   EOF
   ```

2. `mkdocs.yml`의 `nav`나 `docs/index.md` 같은 목록 `page`에 새 글 `link`를 적는다.

   ```
   nav:
     - Posts: index.md
     - About: about.md
     - Projects: projects/index.md
     - First Post: posts/2026-12-01-first-post.md
   ```

3. `mkdocs serve`로 `browser`에서 화면을 확인한 뒤 `git add` → `git commit` → `git push`로 `repository`에 올린다.

   ```
   mkdocs serve -a 127.0.0.1:8000
   ```

   확인을 마친 뒤 새 터미널(또는 `Ctrl + C`로 `server`를 끈 뒤) 아래 `command`로 반영한다.

   ```
   git add docs/posts/2026-12-01-first-post.md mkdocs.yml
   git commit -m "Add first post and update nav"
   git push origin HEAD
   ```

## 2. Python 가상환경과 MkDocs 설치

시스템 전역 Python `package`와 충돌하지 않도록 가상환경(`.venv`)을 만든 뒤 설치한다.

```
mkdir -p ~/projects/my-blog
cd ~/projects/my-blog
python3 -m venv .venv
source .venv/bin/activate

pip install mkdocs-material
mkdocs new .
```

`mkdocs new .`를 실행하면 기본 설정 `file`인 `mkdocs.yml`과 첫 화면 `docs/index.md`가 생성된다.

### 먼저 설치하고 나중에 `theme`를 골라도 괜찮다

처음부터 어떤 `theme`가 나에게 맞을지 완벽하게 결정하려고 애쓰지 않아도 된다. 

`pip install`로 외부 `package`를 받는 방식(예: `mkdocs-material`처럼 PyPI에 올라온 `theme` `package`를 설치하고 `mkdocs.yml`의 `theme.name`에 해당 `theme` 이름을 적는 방식)을 기준으로 하면, **일단 기본 `package`를 설치해 화면을 띄운 뒤 나중에 언제든 `theme`를 갈아타 볼 수 있기 때문**이다.

1. 가상환경(`.venv`)을 켠 상태에서 원하는 `theme` `package`를 `pip install`로 설치한다.

   ```
   pip install mkdocs-material
   ```

2. `mkdocs new .`로 기본 뼈대를 만든 뒤, `mkdocs.yml`의 `theme.name`에 사용할 `theme` 이름을 적는다.

   ```
   theme:
     name: material
   ```

3. `mkdocs serve`로 실제 화면을 보면서 내 취향에 맞는지 확인한다. 

4. 

5. 다른 `theme`를 써보고 싶을 때는 새 `package`를 설치하고 `mkdocs.yml`의 `theme.name`만 바꾸면 되며, 언제든 다시 원래 `theme`로 되돌릴 수 있다.

## 3. `.gitignore`와 `mkdocs.yml` 기본 세팅

`build`할 때마다 만들어지는 `site/` `folder`와 가상환경 `.venv/`는 `.gitignore`에 넣어 `repository`에 섞이지 않게 한다.

```
cat << 'EOF' > .gitignore
.venv/
site/
__pycache__/
.DS_Store
EOF
```

이어서 `mkdocs.yml`에 `site_name`, `theme`, `palette`, `features`, `nav`, `extra_css`를 작성한다.

```
site_name: "KorChris — 기술 정리노트 & 포트폴리오"
site_url: "https://korchris.github.io/"
repo_url: "https://github.com/KorChris/korchris.github.io"
repo_name: "KorChris/korchris.github.io"

theme:
  name: material
  language: ko
  palette:
    - scheme: default
      primary: white
      accent: red
      toggle:
        icon: material/brightness-7
        name: 다크 모드로 전환
    - scheme: slate
      primary: slate
      accent: teal
      toggle:
        icon: material/brightness-4
        name: 라이트 모드로 전환
  features:
    - navigation.top
    - search.suggest
    - search.highlight
    - content.code.copy

nav:
  - Posts: index.md
  - About: about.md
  - Projects: projects/index.md

extra_css:
  - stylesheets/extra.css

markdown_extensions:
  - pymdownx.highlight:
      anchor_linenums: true
  - pymdownx.superfences
  - pymdownx.arithmatex:
      generic: true
  - tables
  - admonition
  - attr_list
```

## 4. 어떤 `theme`와 스타일이 있을까? 

처음부터 선택지를 너무 많이 열면 방향을 잡기 어려울 수 있지만, **원하는 화면 구성과 특징**을 미리 비교해 두면 내 블로그나 `portfolio`가 어떤 모습이어야 할지 훨씬 선명해진다.

### 4-1. 문서/노트형 (`mkdocs-material` 계열)

* **특징:** `palette` 기반 라이트/다크 `mode` 전환, `search.suggest`·`search.highlight`, `code` 복사 `button`, `admonition` 강조 박스와 수식 렌더링(`arithmatex`) 등 기술 문서·학습 노트용 `feature`가 탄탄하다.

* **화면 구성:** 상단 `header`(브랜드, `nav` `link`, 검색 `button`, `palette` 토글), 좌측 계층형 `navigation` `sidebar`, 중앙 본문 영역(`heading`, `code` `block`, 강조 박스), 우측 목차(`TOC`)로 정돈된다.

* **어울리는 경우:** 개념 정리 노트, 기술 레퍼런스, 실험·실습 기록처럼 목차와 검색이 중요한 학습 아카이브에 잘 맞는다.

### 4-2. 사이드바 매뉴얼형 (`mkdocs-readthedocs` / `mkdocs-windmill` 계열)

* **특징:** 문서의 위계와 목차를 한눈에 파악하기 쉬운 전통적인 소프트웨어 매뉴얼·가이드 중심 구조다.

* **화면 구성:** 좌측에 고정 `sidebar` `navigation`이 자리 잡고(종종 어두운 톤 배경과 명확한 메뉴 목록을 둠), 우측에 넓고 담백한 문서 본문과 `code` `block`이 배치된다.

* **어울리는 경우:** 라이브러리 설명서, 단계별 설치·운영 매뉴얼, 계층형 문서를 차분하게 보여주고 싶을 때 적합하다.

### 4-3. 블로그 피드·`portfolio`형 (`Jekyll` · `Hugo` · `Astro` 계열 및 `custom` 피드)

* **특징:** 시간순 또는 주제순 `post` 흐름과 자기소개(`About`)·`project` 소개가 자연스럽게 공존하는 블로그·`portfolio` 중심 구성이다.

* **화면 구성:** 좌·우 `sidebar` 없이 중앙 단일 `column`에 `post` 목록이 이어지며, 상단 `header`에는 `About`·`Projects` 같은 `nav` `link`와 검색 트리거를 두고, 각 `post` 항목마다 **제목 · 요약 발췌 · `Read more` · 하단 좌측 `tag` `badge` + 우측 날짜**가 반복된다.

* **어울리는 경우:** 접속하자마자 `post` 피드가 먼저 보이고, 소개나 `project` 페이지는 상단 `nav`를 클릭해 별도로 살펴보는 `portfolio`형 기술 블로그를 원할 때 잘 맞는다.

다른 MkDocs `theme`를 시험해 보고 싶을 때는 가상환경(`.venv`)에서 `pip install <테마-패키지명>`으로 설치한 뒤 `mkdocs.yml`의 `theme.name`을 바꾸고 `mkdocs serve`로 화면을 확인하면 된다. 언제든 `theme.name: material`로 다시 돌아올 수 있다.

## 5. 로컬 미리보기(`mkdocs serve`)와 GitHub Actions 자동 `deploy`

작성한 `file`과 `style`은 `mkdocs serve`로 `browser`에서 먼저 확인한 뒤, GitHub Actions를 통해 자동으로 `deploy`한다.

```
# 로컬 미리보기
mkdocs serve -a 127.0.0.1:8000
```

`.github/workflows/deploy.yml`을 두고 `repository`의 **Settings → Pages → Build and deployment → Source**를 **GitHub Actions**로 설정해 두면, 아래 `command`만으로 `build`와 `deploy`가 이어진다.

```
git add .
git commit -m "Update blog posts and theme configuration"
git push origin HEAD
```

## 마무리

작은 `.md` `file`을 하나씩 만들고 `git push`로 올리는 흐름만 잡히면, 그다음부터는 글과 `style`을 내 취향대로 조금씩 넓혀 가면 된다.

## Reference

* **Hexo 시작하기 (이전 블로그 글):** <https://korchris.github.io/archive/2017-02-23-07-start-hexo/>

* **MkDocs 공식 문서:** <https://www.mkdocs.org/>

* **Material for MkDocs 문서:** <https://squidfunk.github.io/mkdocs-material/>

* **GitHub Pages & GitHub Actions `deploy` 가이드:** <https://squidfunk.github.io/mkdocs-material/publishing-your-site/#github-actions>