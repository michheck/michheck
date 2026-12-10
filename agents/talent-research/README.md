# TalentResearch Agent

Early source-assisted prototype by Michelle Heck. Two Claude calls: research planning and evidence-grounded synthesis. CLI and Streamlit UI. Sources are supplied by the user; autonomous web retrieval, citation validation and PDF export are not implemented yet.

## Run locally
```sh
pip install -r requirements.txt
export ANTHROPIC_API_KEY=your_key
export ANTHROPIC_MODEL=your_available_model_id
streamlit run app.py
```

CLI: python research.py "Map GPU infrastructure companies" sources.json --depth 3

Sources JSON: [{"url":"https://example.com","excerpt":"Verified public source text"}]

Use only authorized public excerpts. API calls incur costs and transmit input to Anthropic. Review every citation manually. Never commit credentials or candidate data. Live API execution has not been verified.
