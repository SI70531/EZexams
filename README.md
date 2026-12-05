# EZexams

**Site:** https://si70531.github.io/EZexams/

Study notes, practice questions and mock exams for each midterm and final, plus a self-study TOEIC course.

## Layout

```
index.html        Home page
assets/           Shared scripts and styles
<subject>/<exam>/ One folder per exam
toeic/            TOEIC course
tools/            Build scripts, checks and the Cloudflare Worker
```

## Editing

- The four final-exam pages are generated: edit `tools/src/` and run the matching `tools/src/*_build.py`.
- Exam dates are in `assets/ezdates.js`.
- Add new questions at the end of a chapter (answers are saved by position), then run `python3 tools/check.py --lock`.
- Run `python3 tools/stamp.py` after a change (it also runs on push).

## Services

- Progress sync: Supabase, signed in automatically to the account in `OWNER_USER` (`tools/wrangler.toml`).
- AI grading and practice: the Worker `tools/ezexams-worker.js` (Gemini), deployed automatically when it changes.
