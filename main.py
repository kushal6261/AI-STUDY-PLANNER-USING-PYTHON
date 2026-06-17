import ssl
import json
import customtkinter as ctk
import requests

# SSL Certificate Bypass
ssl._create_default_https_context = ssl._create_unverified_context

# Modern UI Theme Setup
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class AcademiaFlowApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Main Window Layout
        self.title("AcademiaFlow: AI Routine Tracker")
        self.geometry("550x800")
        self.resizable(False, False)

        def get_ai_response(user_text):
            try:
                # Using latest gemini-2.5-flash model
                api_key = "AIzaSyAxUgrFbhTsCog4Zuzd1J94iURsFQzCFVo"
                url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
                
                headers = {'Content-Type': 'application/json'}
                
                prompt = f"""
                The user has provided their daily routine details and goals: "{user_text}".
                
                Task: Create a highly personalized, practical, and optimized schedule based on this input.
                Language: The output MUST be entirely in professional English.
                Formatting: Organize the schedule beautifully using clear time-blocks, structured bullet points, or chronological segments. Ensure a perfect balance between their college hours and preparation goals.
                """
                
                payload = {
                    "contents": [{
                        "parts": [{"text": prompt}]
                    }]
                }
                
                response = requests.post(url, headers=headers, json=payload, timeout=60)
                response_json = response.json()
                
                if response.status_code == 200:
                    return response_json['candidates'][0]['content']['parts'][0]['text']
                else:
                    return f"Google Server Error ({response.status_code}): {response_json.get('error', {}).get('message', 'Unknown Error')}"
                    
            except requests.exceptions.Timeout:
                return "Connection Timeout! Google server took too long to respond. Please try again."
            except Exception as e:
                return f"Network Error: Unable to connect to Google API. {str(e)}"

        def on_submit():
            user_text = user_intent.get("1.0", "end-1c").strip()
            if not user_text:
                warning_label.configure(text="Please enter your routine details first!", text_color="red")
                return
            
            warning_label.configure(text="")
            
            # Button changes to Thinking state, but screen DOES NOT close
            start_btn.configure(state="disabled", text="AI is Thinking...")
            self.update()

            # Clear old output and show temporary status
            result_box.configure(state="normal")
            result_box.delete("0.0", "end")
            result_box.insert("0.0", "Updating your routine live, please wait...")
            self.update()

            # Get fresh response from Gemini
            ai_output = get_ai_response(user_text)

            # Insert fresh response into the same box
            result_box.delete("0.0", "end")
            result_box.insert("0.0", ai_output)
            result_box.configure(state="disabled")
            
            # Reset button back to normal
            start_btn.configure(state="normal", text="Update My AI Routine")

        # --- UI LAYOUT (EVERYTHING ON ONE SCREEN) ---
        title_label = ctk.CTkLabel(self, text="AcademiaFlow: Live AI Tracker", font=("Arial", 24, "bold"))
        title_label.pack(pady=(20, 5))

        sub_label = ctk.CTkLabel(self, text="Change text below and click update anytime without restarting!", font=("Arial", 12), text_color="gray")
        sub_label.pack(pady=(0, 10))

        # Input Text Box (Always visible at top)
        user_intent = ctk.CTkTextbox(self, width=480, height=120, font=("Arial", 14))
        user_intent.pack(pady=5)
        user_intent.insert("0.0", "I am a B.Tech student. College hours 8:20 AM to 4:50 PM. Want to prepare for UPSC. Saturday and Sunday are holidays.")

        warning_label = ctk.CTkLabel(self, text="", font=("Arial", 12))
        warning_label.pack(pady=2)

        # Update Button (Always visible in middle)
        start_btn = ctk.CTkButton(self, text="Update My AI Routine", font=("Arial", 15, "bold"), height=40, width=220, corner_radius=8, command=on_submit)
        start_btn.pack(pady=5)

        output_title = ctk.CTkLabel(self, text="Your Personalized Routine 👇", font=("Arial", 15, "bold"), text_color="cyan")
        output_title.pack(pady=(15, 5))

        # Output Text Box (Always visible at bottom and updates live)
        result_box = ctk.CTkTextbox(self, width=480, height=430, font=("Arial", 13))
        result_box.pack(pady=5)
        result_box.insert("0.0", "Your routine will appear here. Edit the text above and click button to change dynamically!")
        result_box.configure(state="disabled")

if __name__ == "__main__":
    app = AcademiaFlowApp()
    app.mainloop()