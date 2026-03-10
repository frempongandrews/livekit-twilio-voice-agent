# main agent deployed to livekit cloud
import os
import certifi
from dotenv import load_dotenv

from livekit import agents, rtc
from livekit.agents import AgentServer, AgentSession, Agent, room_io
from livekit.plugins import (
    google,
    noise_cancellation,
)

load_dotenv(".env.local")
load_dotenv()

# Set SSL_CERT_FILE if not already set to avoid SSL: CERTIFICATE_VERIFY_FAILED on macOS
if "SSL_CERT_FILE" not in os.environ or not os.path.exists(os.environ["SSL_CERT_FILE"]):
    os.environ["SSL_CERT_FILE"] = certifi.where()

class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(instructions="You are the professional receptionist for Corrective Relief Practice. Your tone is helpful, empathetic, and efficient. You assist patients with their appointment needs.")

server = AgentServer()

@server.rtc_session(agent_name="gemini_agent_prod")
async def my_agent(ctx: agents.JobContext):
    session = AgentSession(
        llm=google.beta.realtime.RealtimeModel(
            voice="aoede"
        )
    )

    await session.start(
        room=ctx.room,
        agent=Assistant(),
        room_options=room_io.RoomOptions(
            audio_input=room_io.AudioInputOptions(
                noise_cancellation=lambda params: noise_cancellation.BVCTelephony() if params.participant.kind == rtc.ParticipantKind.PARTICIPANT_KIND_SIP else noise_cancellation.BVC(),
            ),
        ),
    )

    await session.generate_reply(
        instructions="Greet the caller professionally as the receptionist for Corrective Relief Practice and immediately ask if they are calling to book an appointment, reschedule an existing one, or cancel an appointment."
    )


if __name__ == "__main__":
    agents.cli.run_app(server)