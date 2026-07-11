import json
import re
from datetime import datetime, timezone
from io import BytesIO
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

from flask import Flask, render_template, request
from werkzeug.utils import secure_filename

try:
    from pypdf import PdfReader
except ImportError:
    PdfReader = None

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024


SECTION_KEYWORDS = {
    "summary": ["summary", "objective", "profile"],
    "skills": ["skills", "technical skills", "technologies"],
    "experience": ["experience", "work experience", "employment"],
    "projects": ["projects", "portfolio"],
    "education": ["education", "degree", "university", "college"],
}

JOB_PROFILES = {
    "frontend_developer": {
        "label": "Frontend Developer",
        "required": ["html", "css", "javascript", "react", "responsive design", "git"],
        "bonus": ["typescript", "api", "accessibility", "tailwind", "redux", "figma"],
    },
    "backend_developer": {
        "label": "Backend Developer",
        "required": ["python", "sql", "api", "database", "flask", "git"],
        "bonus": ["django", "rest", "authentication", "postgresql", "deployment", "testing"],
    },
    "data_analyst": {
        "label": "Data Analyst",
        "required": ["sql", "excel", "python", "data analysis", "dashboard", "statistics"],
        "bonus": ["power bi", "tableau", "pandas", "visualization", "reporting", "business insights"],
    },
    "machine_learning": {
        "label": "Machine Learning Engineer",
        "required": ["python", "machine learning", "statistics", "model", "data preprocessing", "sql"],
        "bonus": ["scikit-learn", "tensorflow", "pytorch", "nlp", "deployment", "feature engineering"],
    },
    "full_stack": {
        "label": "Full Stack Developer",
        "required": ["html", "css", "javascript", "python", "database", "api"],
        "bonus": ["react", "flask", "django", "sql", "authentication", "deployment"],
    },
}

DEFAULT_PROFILE = "backend_developer"

ACTION_VERBS = [
    "built",
    "created",
    "developed",
    "designed",
    "implemented",
    "improved",
    "optimized",
    "managed",
    "led",
    "analyzed",
    "automated",
    "deployed",
]

GITHUB_API_BASE = "https://api.github.com"

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/resume", methods=["GET", "POST"])
def resume_analyzer():
    result = None
    error = None
    resume_text = ""
    selected_profile = DEFAULT_PROFILE

    if request.method == "POST":
        resume_text = request.form.get("resume_text", "").strip()
        selected_profile = request.form.get("job_profile", DEFAULT_PROFILE)
        resume_file = request.files.get("resume_file")

        if selected_profile not in JOB_PROFILES:
            selected_profile = DEFAULT_PROFILE

        if resume_file and resume_file.filename:
            filename = secure_filename(resume_file.filename)
            lower_filename = filename.lower()
            if lower_filename.endswith(".pdf"):
                resume_text, error = extract_pdf_text(resume_file)
            else:
                error = "Upload a PDF resume."

        if not error:
            if resume_text:
                result = analyze_resume(resume_text, selected_profile)
            else:
                error = "Upload a PDF resume with selectable text, or paste the resume text below."

    return render_template(
        "resume.html",
        result=result,
        error=error,
        resume_text=resume_text,
        job_profiles=JOB_PROFILES,
        selected_profile=selected_profile,
    )


@app.route("/github", methods=["GET", "POST"])
def github_analyzer():
    result = None
    error = None
    username = ""

    if request.method == "POST":
        username = request.form.get("username", "").strip().lstrip("@")

        if not re.fullmatch(r"[A-Za-z0-9-]{1,39}", username or ""):
            error = "Enter a valid GitHub username."
        else:
            result, error = analyze_github_profile(username)

    return render_template(
        "github.html",
        result=result,
        error=error,
        username=username,
    )


def analyze_resume(text, selected_profile):
    profile = JOB_PROFILES[selected_profile]
    clean_text = re.sub(r"\s+", " ", text).strip()
    lower_text = clean_text.lower()
    words = re.findall(r"\b[a-zA-Z][a-zA-Z+#.-]*\b", clean_text)
    word_count = len(words)

    found_sections = [
        name
        for name, keywords in SECTION_KEYWORDS.items()
        if any(keyword in lower_text for keyword in keywords)
    ]
    required_matches = sorted({skill for skill in profile["required"] if skill in lower_text})
    bonus_matches = sorted({skill for skill in profile["bonus"] if skill in lower_text})
    missing_required = sorted(set(profile["required"]) - set(required_matches))
    found_skills = required_matches + bonus_matches
    found_verbs = sorted({verb for verb in ACTION_VERBS if re.search(rf"\b{verb}\b", lower_text)})

    has_email = bool(re.search(r"[\w.+-]+@[\w-]+\.[\w.-]+", clean_text))
    has_phone = bool(re.search(r"(\+?\d[\d\s().-]{8,}\d)", clean_text))
    has_link = any(link in lower_text for link in ["linkedin.com", "github.com", "portfolio", "http"])
    has_bullets = bool(re.search(r"(^|\n)\s*[-*]", text))
    has_quantified_achievement = find_quantified_achievement(text)

    keyword_score = round((len(required_matches) / len(profile["required"])) * 35)
    bonus_score = min(len(bonus_matches) * 2, 7)
    section_score = min(len(found_sections) * 4, 18)
    impact_score = min(len(found_verbs) * 3, 16)
    contact_score = (4 if has_email else 0) + (4 if has_phone else 0) + (4 if has_link else 0)
    format_score = 0
    if 250 <= word_count <= 850:
        format_score += 7
    elif 150 <= word_count < 250 or 850 < word_count <= 1100:
        format_score += 4
    if has_bullets:
        format_score += 5

    score = keyword_score + bonus_score + section_score + impact_score + contact_score + format_score
    score = max(5, score)

    improvements = []
    suggestions = improvements
    if missing_required:
        improvements.append(
            "Add proof for these important "
            + profile["label"]
            + " skills: "
            + ", ".join(missing_required[:4])
            + "."
        )
    if "summary" not in found_sections:
        improvements.append("Add a 2-3 line summary that clearly targets the " + profile["label"] + " role.")
    if "skills" not in found_sections:
        improvements.append("Add a skills section grouped by languages, frameworks, tools, and databases.")
    if "projects" not in found_sections:
        improvements.append("Include 2-3 projects with tech stack, your role, links, and outcomes.")
    if "experience" not in found_sections:
        improvements.append("Add internship, freelance, volunteer, or academic work as experience.")
    if len(found_verbs) < 4:
        improvements.append("Rewrite bullets with stronger action verbs like built, improved, automated, or deployed.")
    if not has_link:
        improvements.append("Add LinkedIn, GitHub, portfolio, or live project links.")
    if not has_email or not has_phone:
        improvements.append("Keep email and phone number clearly visible at the top.")
    if not has_bullets:
        improvements.append("Use concise bullet points so recruiters can scan achievements quickly.")
    if not has_quantified_achievement:
        improvements.append("Add quantified details in Experience or Projects, such as 30% faster, 5 projects, 200 users, or 2 hours saved.")

    strengths = []
    if len(required_matches) >= 4:
        strengths.append("Your resume matches several key requirements for " + profile["label"] + ".")
    if len(found_sections) >= 4:
        strengths.append("Your resume has a solid section structure.")
    if len(found_skills) >= 6:
        strengths.append("Your technical keyword coverage is strong for this profile.")
    if len(found_verbs) >= 4:
        strengths.append("Your bullet language uses active, achievement-focused wording.")
    if has_quantified_achievement:
        strengths.append("Your Experience/Projects section includes quantified impact.")

    if not strengths:
        strengths.append("You have enough content to start building a stronger targeted resume.")

    breakdown = [
        {"label": "Job Match", "score": keyword_score + bonus_score, "max": 42},
        {"label": "Sections", "score": section_score, "max": 18},
        {"label": "Impact", "score": impact_score, "max": 16},
        {"label": "Contact", "score": contact_score, "max": 12},
        {"label": "Format", "score": format_score, "max": 12},
    ]

    return {
        "score": score,
        "profile": profile["label"],
        "word_count": word_count,
        "sections": found_sections,
        "skills": found_skills,
        "required_matches": required_matches,
        "missing_required": missing_required,
        "breakdown": breakdown,
        "strengths": strengths,
        "suggestions": suggestions[:7],
    }


def analyze_github_profile(username):
    user, error = github_get("/users/" + quote(username))
    if error:
        return None, error

    repos, error = github_get("/users/" + quote(username) + "/repos?sort=updated&per_page=30")
    if error:
        return None, error

    public_repos = int(user.get("public_repos") or 0)
    followers = int(user.get("followers") or 0)
    has_bio = bool(user.get("bio"))
    has_avatar = bool(user.get("avatar_url"))
    has_blog = bool(user.get("blog"))
    has_location = bool(user.get("location"))
    has_hireable = user.get("hireable") is True

    non_fork_repos = [repo for repo in repos if not repo.get("fork")]
    described_repos = [repo for repo in non_fork_repos if repo.get("description")]
    live_repos = [repo for repo in non_fork_repos if repo.get("homepage")]
    starred_repos = [repo for repo in non_fork_repos if int(repo.get("stargazers_count") or 0) > 0]
    languages = sorted({repo.get("language") for repo in non_fork_repos if repo.get("language")})
    recent_repos = [repo for repo in non_fork_repos if is_recent_repo(repo.get("updated_at"))]
    portfolio_repos = pick_portfolio_repos(non_fork_repos)

    profile_score = 0
    profile_score += 7 if has_avatar else 0
    profile_score += 8 if has_bio else 0
    profile_score += 5 if has_blog else 0
    profile_score += 4 if has_location else 0
    profile_score += 3 if has_hireable else 0
    profile_score += min(followers, 8)

    repo_score = min(public_repos * 2, 14)
    repo_score += min(len(described_repos) * 2, 12)
    repo_score += min(len(languages) * 3, 12)
    repo_score += min(len(starred_repos) * 2, 6)

    activity_score = min(len(recent_repos) * 5, 20)
    project_score = min(len(live_repos) * 4, 12)
    score = min(profile_score + repo_score + activity_score + project_score, 100)

    strengths = []
    if has_bio:
        strengths.append("Your GitHub profile has a bio, so visitors get quick context about you.")
    if len(non_fork_repos) >= 5:
        strengths.append("You have multiple original repositories recruiters can review.")
    if len(languages) >= 3:
        strengths.append("Your repositories show range across several technologies.")
    if recent_repos:
        strengths.append("Your profile has recent activity, which makes it look active.")
    if live_repos:
        strengths.append("Some repositories include live/demo links, which improves project credibility.")
    if not strengths:
        strengths.append("You have a starting profile that can be improved into a stronger portfolio.")

    suggestions = []
    if not has_bio:
        suggestions.append("Add a short bio with your target role, core stack, and what you are building.")
    if not has_blog:
        suggestions.append("Add a portfolio, LinkedIn, or project website link in your GitHub profile.")
    if len(described_repos) < min(len(non_fork_repos), 5):
        suggestions.append("Add clear descriptions to your best repositories so visitors know what each project does.")
    if len(live_repos) < 2:
        suggestions.append("Add live demo links for your top projects using GitHub Pages, Vercel, Netlify, or Render.")
    if len(recent_repos) < 2:
        suggestions.append("Update or pin recent projects so your profile looks active.")
    if len(languages) < 2:
        suggestions.append("Show at least two technologies through real projects, such as Python plus frontend work.")
    if public_repos < 3:
        suggestions.append("Publish 3-5 polished projects with clean names, READMEs, screenshots, and setup steps.")

    breakdown = [
        {"label": "Profile", "score": profile_score, "max": 35},
        {"label": "Repositories", "score": repo_score, "max": 44},
        {"label": "Activity", "score": activity_score, "max": 20},
        {"label": "Demos", "score": project_score, "max": 12},
    ]

    return {
        "score": score,
        "name": user.get("name") or user.get("login"),
        "login": user.get("login"),
        "avatar_url": user.get("avatar_url"),
        "html_url": user.get("html_url"),
        "bio": user.get("bio"),
        "public_repos": public_repos,
        "followers": followers,
        "following": int(user.get("following") or 0),
        "languages": languages[:10],
        "recent_count": len(recent_repos),
        "described_count": len(described_repos),
        "live_count": len(live_repos),
        "breakdown": breakdown,
        "strengths": strengths,
        "suggestions": suggestions[:7],
        "portfolio_repos": portfolio_repos,
    }, None


def github_get(path):
    request = Request(
        GITHUB_API_BASE + path,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "InterviewIQ-GitHub-Analyzer",
        },
    )

    try:
        with urlopen(request, timeout=10) as response:
            return json.loads(response.read().decode("utf-8")), None
    except HTTPError as exc:
        if exc.code == 404:
            return None, "GitHub user not found. Check the username and try again."
        if exc.code == 403:
            return None, "GitHub API limit reached. Wait a few minutes and try again."
        return None, "GitHub returned an error. Try again later."
    except URLError:
        return None, "Could not connect to GitHub. Check your internet connection."
    except TimeoutError:
        return None, "GitHub took too long to respond. Try again."


def is_recent_repo(updated_at):
    if not updated_at:
        return False

    try:
        updated = datetime.fromisoformat(updated_at.replace("Z", "+00:00"))
    except ValueError:
        return False

    age = datetime.now(timezone.utc) - updated
    return age.days <= 180


def pick_portfolio_repos(repos):
    sorted_repos = sorted(
        repos,
        key=lambda repo: (
            int(repo.get("stargazers_count") or 0),
            repo.get("updated_at") or "",
        ),
        reverse=True,
    )

    return [
        {
            "name": repo.get("name"),
            "description": repo.get("description") or "No description added yet.",
            "language": repo.get("language") or "Not specified",
            "stars": int(repo.get("stargazers_count") or 0),
            "url": repo.get("html_url"),
            "homepage": repo.get("homepage"),
        }
        for repo in sorted_repos[:5]
    ]


def extract_pdf_text(resume_file):
    if PdfReader is None:
        return "", "PDF support needs pypdf. Run: pip install -r requirements.txt"

    try:
        pdf_bytes = BytesIO(resume_file.read())
        reader = PdfReader(pdf_bytes)

        if reader.is_encrypted:
            try:
                reader.decrypt("")
            except Exception:
                return "", "This PDF is password protected. Upload an unlocked PDF."

        text_parts = []

        for page in reader.pages:
            text_parts.append(page.extract_text() or "")

        text = "\n".join(text_parts).strip()
    except Exception:
        return "", "Could not read this PDF. Try exporting it as text or upload another PDF."

    if not text:
        return "", "This PDF looks scanned or image-only, so text cannot be detected. Export it as a text-based PDF or paste the resume text below."

    return text, None


def find_quantified_achievement(text):
    metric_pattern = re.compile(
        r"(\b\d+(\.\d+)?%?\b|\$|users?|clients?|features?|apis?|pages?|dashboards?|days?|weeks?|months?|hours?|seconds?|accuracy|revenue|cost|saved|reduced|increased|improved)",
        re.IGNORECASE,
    )

    for line in extract_achievement_section_lines(text):
        if metric_pattern.search(line):
            return True

    return False


def extract_achievement_section_lines(text):
    achievement_headers = {
        "experience",
        "work experience",
        "professional experience",
        "employment",
        "internship",
        "internships",
        "projects",
        "project experience",
    }
    stop_headers = {
        "education",
        "skills",
        "technical skills",
        "certifications",
        "certificate",
        "summary",
        "objective",
        "profile",
        "contact",
        "personal details",
        "languages",
        "hobbies",
    }

    active = False
    captured = []

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        normalized = re.sub(r"[^a-zA-Z ]", "", line).strip().lower()
        is_short_header = len(normalized.split()) <= 4

        if is_short_header and normalized in achievement_headers:
            active = True
            continue

        if is_short_header and normalized in stop_headers:
            active = False
            continue

        if active:
            captured.append(line.strip(" -*\t"))

    return captured


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
