import logging

from dotenv import load_dotenv
from livekit.agents import (
    AutoSubscribe,
    JobContext,
    JobProcess,
    WorkerOptions,
    cli,
    voice,
)
from livekit.plugins import google


load_dotenv(dotenv_path=".env.local")
load_dotenv()

logger = logging.getLogger("voice-agent")


def prewarm(proc: JobProcess):
    # Preload models or other resources if needed
    pass


async def entrypoint(ctx: JobContext):
    logger.info(f"connecting to room {ctx.room.name}")
    await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)

    # Gemini 2.0/2.5 Multimodal Live API
    # "Aoede" is a female voice.
    # We use Google's RealtimeModel which handles STT, LLM, and TTS in one low-latency stream.
    model = google.beta.realtime.RealtimeModel(
        instructions="You are a helpful and friendly AI assistant. Your voice is pleasant and female.",
        voice="aoede", # Female voice
        model="gemini-2.0-flash", # Or gemini-2.5-flash if available in your region/plan
    )

    # The unified Agent class manages the conversation flow.
    agent = voice.Agent(
        instructions="You are a helpful and friendly AI assistant.",
        llm=model,
    )

    # Start the agent in the room
    agent.start(ctx.room)

    @ctx.room.on("participant_connected")
    def on_participant_connected(participant):
        logger.info(f"participant connected: {participant.identity}")

    logger.info("agent started")


if __name__ == "__main__":
    cli.run_app(
        WorkerOptions(
            entrypoint_fnc=entrypoint,
            prewarm_fnc=prewarm,
        )
    )
