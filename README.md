# Hotel search link preview and CrewAI tutorial

This repository contains a Streamlit/CrewAI hotel-search tutorial and a small offline request validator. It does not provide confirmed prices, availability, or completed reservations.

## Offline quick start (Python 3.12+)

The preview requires only Python's standard library; no credentials, model, browser, installation, or network access are needed.

```bash
python travel_request.py "Hyderabad, India" 2030-02-01 2030-02-03 --adults 2
python -m unittest discover -s tests -v
```

Choose future dates for the preview. The tool validates location, dates and adult count, URL-encodes the destination, and prints a link in the original Kayak tutorial's path format. It does not open the link or confirm that the destination resolves. Rates, taxes, cancellation terms and availability must be verified directly on the provider before any reservation.

## Historical live tutorial (not production-ready)

The existing `app.py`, `app_openai.py`, `browserbase.py` and `kayak.py` are preserved. The original title referred to a local DeepSeek-R1 crew; however, the current code in `app.py` selects a Groq model, and `app_openai.py` uses the CrewAI default model. Both use an external Browserbase session and may incur costs or send data off-device. They do not perform actual bookings.

The original setup used `uv sync` and `streamlit run app.py` or `streamlit run app_openai.py`. The checked-in `.env.example` demonstrates Browserbase/OpenAI placeholders; the Groq variant would additionally require provider configuration. Do not enter real credentials into the existing sidebar or deploy this code as a shared service: it writes user-entered keys to process-global environment variables, initializes agents before input validation, references a missing asset, and permits model-controlled navigation to arbitrary URLs. The live provider paths, their dependencies, and booking results have **not** been tested or verified.

A safe live release would need isolated credentials, controlled destinations and navigation, provider/API authorization, cost and request limits, reliable provenance for results, and explicit user confirmation before any transaction. No cloud or booking service is started by the offline CI.
