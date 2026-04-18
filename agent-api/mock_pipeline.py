import random
import time

def execute_mock_pipeline(session_id: str, message: str) -> dict:
    """
    Simulates the Google ADK execution latency and returns a structurally accurate JSON payload.
    """
    print(f"[{session_id}] [MOCK MODE] Executing mock pipeline for message: {message}")
    
    # Simulate realistic delay of 3 sequential agents
    time.sleep(2.5) 
    
    responses = [
        "I hear your anxiety. Focus on the effort, not the fruit. Let's do a Saksi split.",
        "Your stress comes from attachment. Rest mindfully. I'll block your calendar.",
        "This anger clouds your judgment. Breathe. Let's redirect this energy productively."
    ]
    
    return {
        "chat_response": random.choice(responses),
        "journal_framework_type": random.choice(["saksi", "split", "impermanence"]),
        "ui_color_palette": random.choice(["warm_gold", "deep_slate", "cool_blue"]),
        "ui_audio_texture": random.choice(["chimes", "deep_drone", "silence"])
    }
