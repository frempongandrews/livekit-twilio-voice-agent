# LiveKit Gemini Voice Agent

This is a basic speech-to-speech voice agent using LiveKit and Google's Gemini 2.0 Multimodal Live API.

## Prerequisites

1.  **LiveKit Cloud Project**: Create a project at [cloud.livekit.io](https://cloud.livekit.io).
2.  **Google API Key**: Get a Gemini API key from [aistudio.google.com](https://aistudio.google.com).
3.  **Python 3.10+**

## Setup

1.  Clone this repository (or go to the directory).
2.  Install dependencies:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```
3.  Copy `.env.example` to `.env` and fill in your credentials:
    ```bash
    cp .env.example .env
    ```

## Running the Agent

1.  Start the agent:
    ```bash
    python3 agent.py dev
    ```
2.  Open the [LiveKit Agents Playground](https://agents-playground.livekit.io/) to test it.

## Configuration

-   **Model**: Uses `gemini-2.0-flash`.
-   **Voice**: Uses `Aoede` (female voice). Available options: `Puck`, `Charon`, `Kore`, `Fenrir`, `Aoede`.
