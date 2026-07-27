# TODO: Fix Implementation Progress

## Fix 1: Rename GOOGLE_API_KEY to GEMINI_API_KEY
- [x] `config.py` line 14: `GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")`
- [x] `config.py` line 53: `google_api_key=Config.GEMINI_API_KEY`
- [ ] `.env` file: Manual rename from `GOOGLE_API_KEY` to `GEMINI_API_KEY`

## Fix 2: Add `{audience}` to outline, grammar, seo, refiner prompts
- [x] `pipeline/outline.py` — already has `{audience}` and `audience="general"` parameter
- [x] `pipeline/grammar.py` — added `{audience}` to prompt, `audience` to function signature and invoke
- [x] `pipeline/seo.py` — added `{audience}` to prompt, `audience` to function signature and invoke
- [x] `pipeline/refiner.py` — added `{audience}` to prompt, `audience` to function signature and invoke
- [x] `prompts/router.py` — already has `{audience}` for all 4 content types
- [x] `pipeline/writer.py` — already has `audience="general"` parameter

## Fix 3: Pass `audience` parameter through chain.py invoke calls
- [x] `pipeline/chain.py` — `generate_outline(..., audience)`; `write_content(..., audience)`; `improve(..., audience)`; `optimize(..., audience)`; `refine(..., audience)`

## Fix 4: Pass `audience` from app.py to run_pipeline
- [x] `app.py` — reads `audience = st.session_state.get("audience", "general")` and passes to `run_pipeline(..., audience=audience)`
- [x] `pipeline/chain.py` — accepts `audience="general"` parameter in `run_pipeline()`

## Fix 5: Use pipeline's progress values for progress bar
- [x] `pipeline/chain.py` — each `yield {"type": "status", ..., "progress": N}` includes dynamic progress values (10, 25, 45, 60, 75, 82, 90, 98, 100)
- [x] `app.py` — removed hardcoded `progress_values` dict, now uses `progress_bar.progress(step.get("progress", 0) / 100)`

## Fix 6: Gemini-powered chat title generation
- [x] `app.py` — `generate_chat_title()` tries Gemini first, falls back to extractive method

## Fix 7: Replace broken JS copy button with selectable code block
- [x] `app.py` — removed `col_d4` JS copy button, replaced with `st.code(content, language="markdown")` for selectable text

## Fix 8: Replace generic error message with context-aware handler
- [x] `app.py` — added `get_error_message()` function with checks for: API key errors, timeouts, rate limits, model not found, safety blocks
- [x] `app.py` — updated exception handler to use `get_error_message(e)`

## Testing
- [ ] Verify imports work: `python -c "from pipeline.chain import run_pipeline"`
- [ ] Verify Streamlit app launches: `streamlit run app.py`
