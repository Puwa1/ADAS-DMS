from cProfile import label
import customtkinter as ctk
import tkinter as tk
from tkinter import CENTER, ttk

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Generate Command ADAS & DMS")
        self.geometry("1200x780")
        try:
            self.state("zoomed")  # เปิดแบบเต็มหน้าจอบน Windows
        except Exception:
            pass

        # Header
        header = ctk.CTkFrame(self, height=80)
        header.pack(fill="x", padx=12, pady=(12, 6))
        ctk.CTkLabel(header, text="Generate Command ADAS & DMS", font=ctk.CTkFont(size=20, weight="bold")).pack(anchor="w", padx=0, pady=(8, 0))
        ctk.CTkLabel(header, text="Thai UI • Algorithm/Sensitivity/Voice enabled • GET(255) • HA/HD/HC sliders", font=ctk.CTkFont(size=12)).pack(anchor="w", padx=0)

        # Content area
        self.content = ctk.CTkFrame(self)
        self.content.pack(fill="both", expand=True, padx=12, pady=12)

        # Create a ttk.Notebook and put pages into it
        self.notebook = ttk.Notebook(self.content)
        self.notebook.pack(fill="both", expand=True)

        self.pages = {}
        self.create_pages()
        self.HAHD_pages()

        # ซ่อนแท็บ Notebook และเพิ่มเมนูปุ่มใหญ่กึ่งกลาง
        try:
            style = ttk.Style()
            style.layout('TNotebook.Tab', [])
        except Exception:
            pass
        nav_values = ["คำสั่ง (SET/GET)", "HA/HD/HC", "คำสั่งหลัก"]
        self.nav = ctk.CTkSegmentedButton(self.content, values=nav_values, font=ctk.CTkFont(size=16, weight="bold"))
        def _on_nav(value):
            if value == "คำสั่ง (SET/GET)":
                self.show_page("set")
            elif value == "HA/HD/HC":
                self.show_page("threshold")
            else:
                self.show_page("quick")
        self.nav.configure(command=_on_nav)
        self.nav.pack(pady=(6, 4), before=self.notebook)
        self.nav.set("HA/HD/HC")
        _on_nav("HA/HD/HC")

        # select first tab
        try:
            self.notebook.select(0)
        except Exception:
            pass

    def create_pages(self):
        # --- SET page: three columns ---
        page_set = ctk.CTkFrame(self.notebook)

        # layout frames (left, middle, right)
        left = ctk.CTkFrame(page_set, width=320)
        middle = ctk.CTkScrollableFrame(page_set)
        right = ctk.CTkFrame(page_set, width=360)

        left.grid(row=0, column=0, sticky="nsew", padx=(8, 12), pady=8)
        middle.grid(row=0, column=1, sticky="nsew", padx=(0, 12), pady=8)
        right.grid(row=0, column=2, sticky="nsew", padx=(0, 8), pady=8)

        page_set.grid_columnconfigure(0, weight=1)
        page_set.grid_columnconfigure(1, weight=2)
        page_set.grid_columnconfigure(2, weight=1)
        page_set.grid_rowconfigure(0, weight=1)

        # Left column - Type & Event (simplified)
        ctk.CTkLabel(left, text="โหมดคำสั่ง", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(6,8))
        ctk.CTkLabel(left, text="เลือกหัวข้อ SET / GET").pack(anchor="w")
        setget_mode = tk.StringVar(value="SET (สร้างคำสั่งตั้งค่า)")
        setget_cb = ctk.CTkComboBox(left, values=["SET (สร้างคำสั่งตั้งค่า)", "GET (สร้างคำสั่งอ่านค่า)"], width=280, variable=setget_mode,
                                     command=lambda v: (compose_cmd() if v.startswith("SET") else self.show_page("get")))
        setget_cb.pack(anchor="w", pady=6, fill="x")
        ctk.CTkLabel(left, text="ชนิดและเหตุการณ์", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(6,8))
        ctk.CTkLabel(left, text="Type").pack(anchor="w", pady=(6,2))
        cb_type = ctk.CTkComboBox(left, values=["dms", "adas"], width=220)
        cb_type.set("dms")
        cb_type.pack(pady=4)

        ctk.CTkLabel(left, text="Event").pack(anchor="w", pady=(8,2))
        dms_events = ["1 : Eyes Close", "2 : Call (Phone)", "3 : Smoke", "4 : Distraction",
                      "5 : Driver Abnormal", "6 : Yawn", "7 : Infrared Blocking", "8 : occlusion", "10 : Safety belt"]
        adas_events = ["1 : Forward Collison", "2 : Lane deviation", "3 : Vehicle distance too close", "4 : pedestrain collison"]
        cb_event = ctk.CTkComboBox(left, values=dms_events, width=220)
        cb_event.set(dms_events[0])
        cb_event.pack(pady=4)
        # สไตล์ข้อความเล็กแบบรวม
        SMALL_FONT = ctk.CTkFont(size=12)
        SMALL_COLOR = "#2b6cb0"
        ctk.CTkLabel(left, text="เลือกชนิด DMS/ADAS และเหตุการณ์ที่ต้องการตั้งค่า", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(8,2))

        ctk.CTkLabel(left, text="เสียงแจ้งเตือน (ตัวเลือกเสริม)",font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(10,2))
        ctk.CTkLabel(left, text="เลือกการตั้งค่าเสียง",font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(11,2))
        cb_alert = ctk.CTkComboBox(left, values=["- ไม่ใช่ -", "ปรับระดับเสียงระบบ", "ปรับระดับเสียงแจ้งเตือน DMS/ADAS","ส่งเสียงผ่าน TTS"
                                                 ,"ส่งเสียงผ่าน ADAS"], width=220)   
        cb_alert.set("- ไม่ใช่ -")
        cb_alert.pack(pady=4)

        # Middle column - parameter groups (ตามภาพ)
        ctk.CTkLabel(middle, text="พารามิเตอร์ (ปรับค่าได้เป็นส่วนๆ)", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(6,8))

        # Algorithm & Voice
        alg_voice = ctk.CTkFrame(middle)
        alg_voice.pack(fill="x", pady=6)
        ctk.CTkLabel(alg_voice, text="Algorithm & Voice", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w")
        row1 = ctk.CTkFrame(alg_voice); row1.pack(fill="x", pady=(6,2))
        ctk.CTkLabel(row1, text="Algorithm", width=120).pack(side="left", padx=6)
        algorithm_var = tk.StringVar(value="-1")
        algorithm_cb = ctk.CTkComboBox(row1, values=["ค่าคงเดิม (-1)", "เปิด (1)", "ปิด (0)"], width=220)
        algorithm_cb.set("ค่าคงเดิม (-1)"); algorithm_cb.pack(side="left", padx=6)
        row2 = ctk.CTkFrame(alg_voice); row2.pack(fill="x", pady=(6,2))
        ctk.CTkLabel(row2, text="Voice Alarm", width=120).pack(side="left", padx=6)
        voice_var = tk.StringVar(value="-1")
        voice_cb = ctk.CTkComboBox(row2, values=["ค่าคงเดิม (-1)", "เปิด (1)", "ปิด (0)"], width=220)
        voice_cb.set("ค่าคงเดิม (-1)"); voice_cb.pack(side="left", padx=6)

        # Speed
        speed_group = ctk.CTkFrame(middle)
        speed_group.pack(fill="x", pady=6)
        ctk.CTkLabel(speed_group, text="Speed", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w")
        speed_mode = tk.StringVar(value="default")
        mode_row = ctk.CTkFrame(speed_group); mode_row.pack(fill="x", pady=(4,2))
        ctk.CTkLabel(mode_row, text="Speed (Km/h)", width=120).pack(side="left", padx=6)
        ctk.CTkRadioButton(mode_row, text="ค่าคงเดิม", variable=speed_mode, value="default").pack(side="left", padx=6)
        ctk.CTkRadioButton(mode_row, text="ปรับค่าได้", variable=speed_mode, value="custom").pack(side="left", padx=6)
        speed_val = tk.IntVar(value=112)
        slider_row = ctk.CTkFrame(speed_group); slider_row.pack(fill="x", pady=(6,2))
        speed_slider = ctk.CTkSlider(slider_row, from_=0, to=200, number_of_steps=200)
        speed_slider.set(speed_val.get()); speed_slider.pack(side="left", fill="x", expand=True, padx=6)
        speed_entry = ctk.CTkEntry(slider_row, width=80)
        speed_entry.insert(0, str(speed_val.get())); speed_entry.pack(side="left", padx=6)
        # หน่วยและคำอธิบาย (เล็ก)
        ctk.CTkLabel(speed_group, text="กม./ชม.", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="e", padx=6)
        ctk.CTkLabel(speed_group, text="โหมด \"ปรับค่าได้\" ตั้งค่าได้ตั้งแต่ 0 ถึง 200. โหมด \"ค่าคงเดิม\" จะดึงค่าปัจจุบันจากอุปกรณ์.", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(2,6))

        def _on_speed_slider(value):
            speed_val.set(int(value))
            speed_entry.delete(0, "end"); speed_entry.insert(0, str(speed_val.get()))
            compose_cmd()
        speed_slider.configure(command=_on_speed_slider)

        # Sensitivity
        sens_group = ctk.CTkFrame(middle)
        sens_group.pack(fill="x", pady=6)
        ctk.CTkLabel(sens_group, text="Sensitivity", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w")
        ctk.CTkLabel(sens_group, text="Sensitivity", width=120).pack(anchor="w")
        sens_options_dms = ["ค่าคงเดิม (-1)", "HIGH (1)", "Medium (2)", "Low (3)"]
        sens_options_adas = ["ค่าคงเดิม (-1)", "HIGH (1)", "Medium High (4)", "Medium (2)", "Medium Low (5)", "Low (3)"]
        sensitivity_cb = ctk.CTkComboBox(sens_group, values=sens_options_dms, width=220)
        sensitivity_cb.set("ค่าคงเดิม (-1)"); sensitivity_cb.pack(anchor="w", pady=(4,2))
        # คำแนะนำเล็กสำหรับ Sensitivity
        ctk.CTkLabel(sens_group, text="เลือก \"ค่าคงเดิม\" เพื่อคงค่าจากอุปกรณ์ หรือกำหนดระดับความไวที่ต้องการ.", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(2,6))

        # Timing
        timing_group = ctk.CTkFrame(middle)
        timing_group.pack(fill="x", pady=6)
        ctk.CTkLabel(timing_group, text="Timing", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w")
        # Action Duration
        ad_mode = tk.StringVar(value="default")
        ad_row = ctk.CTkFrame(timing_group); ad_row.pack(fill="x", pady=(6,2))
        ctk.CTkLabel(ad_row, text="Action Duration (ms)", width=160).pack(side="left", padx=6)
        ctk.CTkRadioButton(ad_row, text="ค่าคงเดิม", variable=ad_mode, value="default").pack(side="left", padx=6)
        ctk.CTkRadioButton(ad_row, text="ปรับค่าได้", variable=ad_mode, value="custom").pack(side="left", padx=6)
        ad_val = tk.IntVar(value=0)
        ad_ctrl = ctk.CTkFrame(timing_group); ad_ctrl.pack(fill="x", pady=(4,2))
        ad_slider = ctk.CTkSlider(ad_ctrl, from_=0, to=10000, number_of_steps=100)
        ad_slider.set(ad_val.get()); ad_slider.pack(side="left", fill="x", expand=True, padx=6)
        ad_entry = ctk.CTkEntry(ad_ctrl, width=80)
        ad_entry.insert(0, str(ad_val.get())); ad_entry.pack(side="left", padx=6)
        # หน่วยและคำอธิบาย (เล็ก)
        ctk.CTkLabel(timing_group, text="มิลลิวินาที", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="e", padx=6)
        ctk.CTkLabel(timing_group, text="โหมด \"ปรับค่าได้\" ตั้งค่าได้ตั้งแต่ 0 ถึง 10000. โหมด \"ค่าคงเดิม\" จะดึงค่าปัจจุบันจากอุปกรณ์.", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(2,6))
        def _on_ad_slider(value):
            ad_val.set(int(value))
            ad_entry.delete(0, "end"); ad_entry.insert(0, str(ad_val.get()))
            compose_cmd()
        ad_slider.configure(command=_on_ad_slider)
        # Alarm Interval
        ai_mode = tk.StringVar(value="default")
        ai_row = ctk.CTkFrame(timing_group); ai_row.pack(fill="x", pady=(6,2))
        ctk.CTkLabel(ai_row, text="Alarm Interval (s)", width=160).pack(side="left", padx=6)
        ctk.CTkRadioButton(ai_row, text="ค่าคงเดิม", variable=ai_mode, value="default").pack(side="left", padx=6)
        ctk.CTkRadioButton(ai_row, text="ปรับค่าได้", variable=ai_mode, value="custom").pack(side="left", padx=6)
        ai_val = tk.IntVar(value=0)
        ai_ctrl = ctk.CTkFrame(timing_group); ai_ctrl.pack(fill="x", pady=(4,2))
        ai_slider = ctk.CTkSlider(ai_ctrl, from_=0, to=3600, number_of_steps=120)
        ai_slider.set(ai_val.get()); ai_slider.pack(side="left", fill="x", expand=True, padx=6)
        ai_entry = ctk.CTkEntry(ai_ctrl, width=80)
        ai_entry.insert(0, str(ai_val.get())); ai_entry.pack(side="left", padx=6)
        # หน่วยและคำอธิบาย (เล็ก)
        ctk.CTkLabel(timing_group, text="วินาที", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="e", padx=6)
        ctk.CTkLabel(timing_group, text="โหมด \"ปรับค่าได้\" ตั้งค่าได้ตั้งแต่ 0 ถึง 3600. โหมด \"ค่าคงเดิม\" จะดึงค่าปัจจุบันจากอุปกรณ์.", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(2,6))
        def _on_ai_slider(value):
            ai_val.set(int(value))
            ai_entry.delete(0, "end"); ai_entry.insert(0, str(ai_val.get()))
            compose_cmd()
        ai_slider.configure(command=_on_ai_slider)

        # Right column - Preview
        ctk.CTkLabel(right, text="พรีวิวคำสั่ง / คัดลอก", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(6,8))
        preview = ctk.CTkTextbox(right, width=340, height=260)
        preview.pack(pady=6)
        preview.configure(state="disabled")
        def _update_preview(text):
            preview.configure(state="normal")
            preview.delete("0.0", "end")
            preview.insert("0.0", text)
            preview.configure(state="disabled")
        # ข้อความเล็กใต้พรีวิว
        ctk.CTkLabel(right, text="ช่องผลลัพธ์เป็นแบบอ่านอย่างเดียว", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(2,6))

        btn_frame = ctk.CTkFrame(right)
        btn_frame.pack(pady=(6,4))
        # ระบบเสียง: ปรับระดับเสียงระบบ (0-6)
        volume_var = tk.IntVar(value=6)
        alert_frame = ctk.CTkFrame(middle)
        ctk.CTkLabel(alert_frame, text="ปรับระดับเสียงระบบ (0-6)", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w")
        row_v = ctk.CTkFrame(alert_frame); row_v.pack(fill="x", pady=(6,2))
        slider_v = ctk.CTkSlider(row_v, from_=0, to=6, number_of_steps=6)
        slider_v.set(volume_var.get()); slider_v.pack(side="left", fill="x", expand=True, padx=6)
        entry_v = ctk.CTkEntry(row_v, width=80)
        entry_v.insert(0, str(volume_var.get())); entry_v.pack(side="left", padx=6)
        def compose_volume_cmd():
            cmd = f"<EXT00HEXT32/dvr/bin/bsjctl VolumeSize set {int(volume_var.get())}>"
            _update_preview(cmd)
        def _on_vol_slider(val):
            volume_var.set(int(float(val)))
            entry_v.delete(0, "end"); entry_v.insert(0, str(volume_var.get()))
            compose_volume_cmd()
        slider_v.configure(command=_on_vol_slider)
        def _on_vol_entry(e):
            try:
                v = int(entry_v.get() or 0)
            except:
                return
            v = max(0, min(6, v))
            volume_var.set(v); slider_v.set(v)
            compose_volume_cmd()
        entry_v.bind("<KeyRelease>", _on_vol_entry)
        # ซ่อนเริ่มต้น
        alert_frame.pack_forget()
        def compose_tts_cmd():
            cmd = "<EXT00HEXT30/dvr/bin/bsjctl loudtype set 1>"
            _update_preview(cmd)
        def compose_adas_sound_cmd():
            cmd = "<EXT00HEXT30/dvr/bin/bsjctl loudtype set 0>"
            _update_preview(cmd)
        alert_dmsadas_vol = tk.IntVar(value=7)
        alert_dmsadas_type = tk.StringVar(value="dms")
        alert_dmsadas_frame = ctk.CTkFrame(middle)
        ctk.CTkLabel(alert_dmsadas_frame, text="ปรับระดับเสียงแจ้งเตือน DMS/ADAS (0-8)", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w")
        row_t = ctk.CTkFrame(alert_dmsadas_frame); row_t.pack(fill="x", pady=(6,2))
        ctk.CTkLabel(row_t, text="Type", width=120).pack(side="left", padx=6)
        alert_type_cb = ctk.CTkComboBox(row_t, values=["dms","adas"], variable=alert_dmsadas_type, width=220)
        alert_type_cb.pack(side="left", padx=6)
        row_av = ctk.CTkFrame(alert_dmsadas_frame); row_av.pack(fill="x", pady=(6,2))
        slider_av = ctk.CTkSlider(row_av, from_=0, to=8, number_of_steps=8)
        slider_av.set(alert_dmsadas_vol.get()); slider_av.pack(side="left", fill="x", expand=True, padx=6)
        entry_av = ctk.CTkEntry(row_av, width=80)
        entry_av.insert(0, str(alert_dmsadas_vol.get())); entry_av.pack(side="left", padx=6)
        def compose_alert_dmsadas_cmd():
            t = alert_dmsadas_type.get().strip().lower()
            t = "dms" if "dms" in t else "adas"
            cmd = f"<EXT00HEXT42/dvr/bin/bsjctl alarm vol set {t} 255 1 2 {int(alert_dmsadas_vol.get())}>"
            _update_preview(cmd)
        def _on_av_slider(val):
            alert_dmsadas_vol.set(int(float(val)))
            entry_av.delete(0, "end"); entry_av.insert(0, str(alert_dmsadas_vol.get()))
            compose_alert_dmsadas_cmd()
        slider_av.configure(command=_on_av_slider)
        def _on_av_entry(e):
            try:
                v = int(entry_av.get() or 0)
            except:
                return
            v = max(0, min(8, v))
            alert_dmsadas_vol.set(v); slider_av.set(v)
            compose_alert_dmsadas_cmd()
        entry_av.bind("<KeyRelease>", _on_av_entry)
        alert_type_cb.configure(command=lambda _: compose_alert_dmsadas_cmd())
        alert_dmsadas_frame.pack_forget()
        def compose_cmd():
            type_label = cb_type.get().strip()
            type_val = "dms" if "dms" in type_label.lower() else "adas"
            def _map_onoff(label):
                if "เปิด" in label:
                    return 1
                if "ปิด" in label:
                    return 0
                return -1
            if cb_alert.get().strip().startswith("ปรับระดับเสียงระบบ"):
                compose_volume_cmd(); return
            if cb_alert.get().strip().startswith("ปรับระดับเสียงแจ้งเตือน DMS/ADAS"):
                compose_alert_dmsadas_cmd(); return
            if cb_alert.get().strip().startswith("ส่งเสียงผ่าน TTS"):
                compose_tts_cmd(); return
            if cb_alert.get().strip().startswith("ส่งเสียงผ่าน ADAS"):
                compose_adas_sound_cmd(); return
            try:
                ev_label = cb_event.get().strip()
                ev_id = int(ev_label.split(":", 1)[0].strip())
            except:
                ev_id = -1
            alg = _map_onoff(algorithm_cb.get())
            voice = _map_onoff(voice_cb.get())
            sens_label = sensitivity_cb.get().strip()
            if "ค่าคงเดิม" in sens_label:
                sens = -1
            elif "Medium High" in sens_label:
                sens = 4
            elif "Medium Low" in sens_label:
                sens = 5
            elif "HIGH" in sens_label:
                sens = 1
            elif "Medium" in sens_label:
                sens = 2
            elif "Low" in sens_label:
                sens = 3
            else:
                try:
                    sens = int(sens_label)
                except:
                    sens = -1
            speed = speed_val.get() if speed_mode.get() == "custom" else -1
            duration = ad_val.get() if ad_mode.get() == "custom" else -1
            interval = ai_val.get() if ai_mode.get() == "custom" else -1
            p = [-1, alg, voice, speed, sens, duration, interval, -1]
            if type_val == "adas":
                cmd = f"<EXT00HEXT54/dvr/bin/bsjctl alarm Setting set adas {ev_id} {p[0]} {p[1]} {p[2]} {p[3]} {p[4]} {p[5]} {p[6]} {p[7]}>"
            else:
                cmd = f"<EXT00HEXT53/dvr/bin/bsjctl alarmSetting set dms {ev_id} {p[0]} {p[1]} {p[2]} {p[3]} {p[4]} {p[5]} {p[6]} {p[7]}>"
            _update_preview(cmd)
        def reset_setget():
            cb_type.set("dms")
            algorithm_cb.set("ค่าคงเดิม (-1)"); voice_cb.set("ค่าคงเดิม (-1)")
            speed_mode.set("default"); speed_val.set(112); speed_slider.set(112)
            speed_entry.delete(0, "end"); speed_entry.insert(0, "112")
            sensitivity_cb.set("ค่าคงเดิม (-1)")
            ad_mode.set("default"); ad_val.set(0); ad_slider.set(0)
            ad_entry.delete(0, "end"); ad_entry.insert(0, "0")
            ai_mode.set("default"); ai_val.set(0); ai_slider.set(0)
            ai_entry.delete(0, "end"); ai_entry.insert(0, "0")
            setget_mode.set("SET (สร้างคำสั่งตั้งค่า)")
            cb_event.configure(values=dms_events)
            cb_event.set(dms_events[0])
            cb_alert.set("- ไม่ใช่ -")
            try:
                alert_frame.pack_forget()
            except Exception:
                pass
            try:
                alert_dmsadas_frame.pack_forget()
            except Exception:
                pass
            compose_cmd()
        ctk.CTkButton(btn_frame, text="Copy Full", width=120, command=lambda: (self.clipboard_clear(), self.clipboard_append(preview.get("0.0", "end").strip()))).pack(side="left", padx=6)
        ctk.CTkButton(btn_frame, text="Reset", width=120, command=reset_setget).pack(side="left", padx=6)

        # Bind changes
        def _on_type_change():
            tv = cb_type.get().strip().lower()
            if "adas" in tv:
                cb_event.configure(values=adas_events)
                cb_event.set(adas_events[0])
                sensitivity_cb.configure(values=sens_options_adas)
                sensitivity_cb.set("ค่าคงเดิม (-1)")
            else:
                cb_event.configure(values=dms_events)
                cb_event.set(dms_events[0])
                sensitivity_cb.configure(values=sens_options_dms)
                sensitivity_cb.set("ค่าคงเดิม (-1)")
            compose_cmd()
        def update_alert_ui():
            val = cb_alert.get().strip()
            if val.startswith("ปรับระดับเสียงระบบ"):
                try:
                    # ซ่อนกลุ่มอื่นให้เหลือเฉพาะปรับระดับเสียงระบบ
                    try:
                        alg_voice.pack_forget()
                    except Exception:
                        pass
                    try:
                        speed_group.pack_forget()
                    except Exception:
                        pass
                    try:
                        sens_group.pack_forget()
                    except Exception:
                        pass
                    try:
                        timing_group.pack_forget()
                    except Exception:
                        pass
                    try:
                        alert_dmsadas_frame.pack_forget()
                    except Exception:
                        pass
                    alert_frame.pack(fill="x", pady=6)
                except Exception:
                    alert_frame.pack(fill="x", pady=6)
                compose_volume_cmd()
            elif val.startswith("ปรับระดับเสียงแจ้งเตือน DMS/ADAS"):
                try:
                    try:
                        alg_voice.pack_forget()
                    except Exception:
                        pass
                    try:
                        speed_group.pack_forget()
                    except Exception:
                        pass
                    try:
                        sens_group.pack_forget()
                    except Exception:
                        pass
                    try:
                        timing_group.pack_forget()
                    except Exception:
                        pass
                    try:
                        alert_frame.pack_forget()
                    except Exception:
                        pass
                    alert_dmsadas_frame.pack(fill="x", pady=6)
                except Exception:
                    alert_dmsadas_frame.pack(fill="x", pady=6)
                compose_alert_dmsadas_cmd()
            elif val.startswith("ส่งเสียงผ่าน TTS"):
                try:
                    try:
                        alg_voice.pack_forget()
                    except Exception:
                        pass
                    try:
                        speed_group.pack_forget()
                    except Exception:
                        pass
                    try:
                        sens_group.pack_forget()
                    except Exception:
                        pass
                    try:
                        timing_group.pack_forget()
                    except Exception:
                        pass
                    try:
                        alert_frame.pack_forget()
                    except Exception:
                        pass
                    try:
                        alert_dmsadas_frame.pack_forget()
                    except Exception:
                        pass
                except Exception:
                    pass
                compose_tts_cmd()
            elif val.startswith("ส่งเสียงผ่าน ADAS"):
                try:
                    try:
                        alg_voice.pack_forget()
                    except Exception:
                        pass
                    try:
                        speed_group.pack_forget()
                    except Exception:
                        pass
                    try:
                        sens_group.pack_forget()
                    except Exception:
                        pass
                    try:
                        timing_group.pack_forget()
                    except Exception:
                        pass
                    try:
                        alert_frame.pack_forget()
                    except Exception:
                        pass
                    try:
                        alert_dmsadas_frame.pack_forget()
                    except Exception:
                        pass
                except Exception:
                    pass
                compose_adas_sound_cmd()
            else:
                try:
                    alert_frame.pack_forget()
                    alert_dmsadas_frame.pack_forget()
                except Exception:
                    pass
                # แสดงกลุ่มค่าเดิมกลับมา
                try:
                    alg_voice.pack(fill="x", pady=6)
                except Exception:
                    pass
                try:
                    speed_group.pack(fill="x", pady=6)
                except Exception:
                    pass
                try:
                    sens_group.pack(fill="x", pady=6)
                except Exception:
                    pass
                try:
                    timing_group.pack(fill="x", pady=6)
                except Exception:
                    pass
                compose_cmd()
        cb_alert.configure(command=lambda _: update_alert_ui())
        cb_type.configure(command=lambda _: _on_type_change())
        cb_event.configure(command=lambda _: compose_cmd())
        algorithm_cb.configure(command=lambda _: compose_cmd())
        voice_cb.configure(command=lambda _: compose_cmd())
        sensitivity_cb.configure(command=lambda _: compose_cmd())
        speed_entry.bind("<KeyRelease>", lambda e: (speed_val.set(int(speed_entry.get() or 0)), compose_cmd()))
        ad_entry.bind("<KeyRelease>", lambda e: (ad_val.set(int(ad_entry.get() or 0)), compose_cmd()))
        ai_entry.bind("<KeyRelease>", lambda e: (ai_val.set(int(ai_entry.get() or 0)), compose_cmd()))
        for rb in [speed_mode, ad_mode, ai_mode]:
            # when any radio changes, recompute
            pass
        compose_cmd()

        # register SET page into notebook
        self.pages["set"] = page_set
        self.notebook.add(page_set, text="คำสั่ง (SET/GET)")

        # --- GET page: simple read-only builder ---
        page_get = ctk.CTkFrame(self.notebook)
        left_g = ctk.CTkFrame(page_get, width=320)
        right_g = ctk.CTkFrame(page_get, width=360)
        left_g.grid(row=0, column=0, sticky="nsew", padx=(8, 12), pady=8)
        right_g.grid(row=0, column=1, sticky="nsew", padx=(0, 8), pady=8)
        page_get.grid_columnconfigure(0, weight=1)
        page_get.grid_columnconfigure(1, weight=1)
        page_get.grid_rowconfigure(0, weight=1)

        ctk.CTkLabel(left_g, text="โหมดคำสั่ง", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(6,8))
        ctk.CTkLabel(left_g, text="เลือกหัวข้อ SET / GET").pack(anchor="w")
        setget_mode_get = tk.StringVar(value="GET (สร้างคำสั่งอ่านค่า)")
        ctk.CTkComboBox(left_g, values=["SET (สร้างคำสั่งตั้งค่า)", "GET (สร้างคำสั่งอ่านค่า)"], width=280, variable=setget_mode_get,
                        command=lambda v: (self.show_page("set") if v.startswith("SET") else _compose_get())).pack(anchor="w", pady=6, fill="x")
        ctk.CTkLabel(left_g, text="Type").pack(anchor="w", pady=(6,2))
        cb_type_get = ctk.CTkComboBox(left_g, values=["dms", "adas"], width=220)
        cb_type_get.set("dms"); cb_type_get.pack(pady=4)
        ctk.CTkLabel(left_g, text="Event").pack(anchor="w", pady=(8,2))
        dms_events_get = ["1 : Eyes Close", "2 : Call (Phone)", "3 : Smoke", "4 : Distraction",
                          "5 : Driver Abnormal", "6 : Yawn", "7 : Infrared Blocking", "8 : occlusion", "10 : Safety belt"]
        adas_events_get = ["1 : FCW", "2 : LDW", "3 : PCW", "4 : HMW", "5 : TSR"]
        cb_event_get = ctk.CTkComboBox(left_g, values=dms_events_get, width=220)
        cb_event_get.set(dms_events_get[0]); cb_event_get.pack(pady=4)
        ctk.CTkLabel(right_g, text="Full GET Command:", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(6,8))
        preview_get = ctk.CTkTextbox(right_g, width=340, height=260)
        preview_get.pack(pady=6)
        preview_get.configure(state="disabled")
        def _update_get(text):
            preview_get.configure(state="normal")
            preview_get.delete("0.0", "end")
            preview_get.insert("0.0", text)
            preview_get.configure(state="disabled")
        def _compose_get():
            t = cb_type_get.get().strip()
            t = "dms" if "dms" in t.lower() else "adas"
            try:
                ev_label = cb_event_get.get().strip()
                ev_id = int(ev_label.split(":", 1)[0].strip())
            except:
                ev_id = 255
            cmd = f"<EXT00HEXT40/dvr/bin/bsjctl alarmSetting get {t} {ev_id}>"
            _update_get(cmd)
        ctk.CTkButton(right_g, text="Copy GET", width=120, command=lambda: (self.clipboard_clear(), self.clipboard_append(preview_get.get("0.0", "end").strip()))).pack(anchor="e", pady=(4,2))
        ctk.CTkLabel(right_g, text="เลือก Event เพื่อให้ค่าแรกของ GET เป็นรหัสเหตุการณ์ของประเภทที่เลือก.", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(8,4))
        def _on_type_change_get():
            tv = cb_type_get.get().strip().lower()
            if "adas" in tv:
                cb_event_get.configure(values=adas_events_get)
                cb_event_get.set(adas_events_get[0])
            else:
                cb_event_get.configure(values=dms_events_get)
                cb_event_get.set(dms_events_get[0])
            _compose_get()
        cb_type_get.configure(command=lambda _: _on_type_change_get())
        cb_event_get.configure(command=lambda _: _compose_get())
        _compose_get()

        self.pages["get"] = page_get
        self.notebook.add(page_get, text="คำสั่งอ่านค่า (GET)")

    def HAHD_pages(self):
        # Threshold page: three columns and live preview
        page_th = ctk.CTkFrame(self.notebook)

        # สไตล์ข้อความเล็กแบบรวม (เฉพาะหน้านี้)
        SMALL_FONT = ctk.CTkFont(size=12)
        SMALL_COLOR = "#2b6cb0"

        # layout frames (left, middle, right)
        left = ctk.CTkFrame(page_th, width=320)
        middle = ctk.CTkFrame(page_th)
        right = ctk.CTkFrame(page_th, width=360)

        left.grid(row=0, column=0, sticky="nsew", padx=(8, 12), pady=8)
        middle.grid(row=0, column=1, sticky="nsew", padx=(0, 12), pady=8)
        right.grid(row=0, column=2, sticky="nsew", padx=(0, 8), pady=8)

        page_th.grid_columnconfigure(0, weight=1)
        page_th.grid_columnconfigure(1, weight=2)
        page_th.grid_columnconfigure(2, weight=1)
        page_th.grid_rowconfigure(0, weight=1)

        # Left column - mode & device
        ctk.CTkLabel(left, text="โหมดคำสั่ง (HA/HD/HC)", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(6,8))
        cmd_mode_var = tk.StringVar(value="GET")
        ctk.CTkRadioButton(left, text="GET ค่าปัจจุบัน", variable=cmd_mode_var, value="GET").pack(anchor="w", pady=4)
        ctk.CTkRadioButton(left, text="SET กำหนดค่าใหม่", variable=cmd_mode_var, value="SET").pack(anchor="w", pady=4)
        ctk.CTkRadioButton(left, text="CLOSE ปรับหรี่/ปิด", variable=cmd_mode_var, value="CLOSE").pack(anchor="w", pady=4)
        # ข้อความเล็กอธิบายโหมด
        ctk.CTkLabel(left, text="GET: อ่านค่า HA/HD/HC ปัจจุบัน • SET: ตั้งค่าใหม่ • CLOSE: ปรับหรี่/ปิดฟังก์ชัน", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(2,8))

        ctk.CTkLabel(left, text="เลือกอุปกรณ์", font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(12,2))
        device_var = tk.StringVar(value="DTRACK")
        cb_device = ctk.CTkComboBox(left, values=["DTRACK", "DTRACK-AI", "DTRACK-4AI", "DTRACK-8AI"], variable=device_var, width=220)
        cb_device.pack(pady=4)
        # ข้อความเล็กใต้การเลือกอุปกรณ์
        ctk.CTkLabel(left, text="เลือกอุปกรณ์สำหรับสร้างคำสั่ง (รหัสจะเปลี่ยนตามรุ่น)", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(2,8))

        # Middle column - SET parameters (appear only in SET mode)
        middle_params = ctk.CTkScrollableFrame(middle)
        middle_info = ctk.CTkFrame(middle)

        # ข้อมูลสำหรับโหมด GET/CLOSE (หน้ากลางว่างตามที่ตกลง)
        ctk.CTkLabel(middle_info, text="โหมดนี้อ่านค่า/สั่งปิด ไม่มีการตั้งค่า", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(6,4))
        ctk.CTkLabel(middle_info, text="เลือก GET หรือ CLOSE จะไม่มีพารามิเตอร์ให้ปรับ ในขวาจะโชว์คำสั่งที่ใช้", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(0,8))

        # Header
        ctk.CTkLabel(middle_params, text="กำหนดค่าพารามิเตอร์ (SET)", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(6,8))
        ctk.CTkLabel(middle_params, text="ปรับตามหัวข้อ: กลุ่ม 1 (เกณฑ์เร็ว/เบรก) • กลุ่ม 2 (เข้าโค้งอันตราย)", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(0,8))

        # ตัวแปรตามภาพ
        acc_var = tk.DoubleVar(value=1.0)
        brake_var = tk.DoubleVar(value=1.0)
        k_var = tk.DoubleVar(value=5.0)
        w1_var = tk.IntVar(value=16)
        v1_var = tk.IntVar(value=20)
        w2_var = tk.IntVar(value=6)
        v2_var = tk.IntVar(value=80)

        def add_slider_entry(parent, text, var, min_val, max_val, step=1.0, is_float=False):
            row = ctk.CTkFrame(parent)
            row.pack(fill="x", pady=6)
            ctk.CTkLabel(row, text=text, width=220).pack(side="left", padx=6)
            entry = ctk.CTkEntry(row, width=80)
            entry.insert(0, f"{var.get():.1f}" if is_float else str(int(var.get())))
            entry.pack(side="right", padx=6)
            steps = int((max_val-min_val)/step) if is_float else int(max_val-min_val)
            steps = steps if steps>0 else 1
            s = ctk.CTkSlider(row, from_=min_val, to=max_val, number_of_steps=steps)
            s.set(float(var.get()))
            s.pack(fill="x", padx=6)
            def on_change(value):
                val = float(value) if is_float else int(round(float(value)))
                var.set(val)
                entry.delete(0, "end")
                entry.insert(0, f"{val:.1f}" if is_float else str(val))
                render_preview()
            s.configure(command=on_change)
            def on_entry_change(e):
                try:
                    val = float(entry.get()) if is_float else int(entry.get())
                except:
                    return
                val = max(min_val, min(max_val, val))
                var.set(val)
                s.set(val)
                render_preview()
            entry.bind("<KeyRelease>", on_entry_change)
            return s, entry

        # กลุ่ม 1: เกณฑ์เร็ว/เบรก
        group1 = ctk.CTkFrame(middle_params, border_width=2, border_color="#cc3333")
        group1.pack(fill="x", pady=(8,6))
        ctk.CTkLabel(group1, text="กลุ่ม 1: เกณฑ์เร็ว/เบรก", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=6, pady=(6,4))
        add_slider_entry(group1, "ออกตัวกระชาก (km/h/s)", acc_var, 0, 200, step=1.0, is_float=False)
        add_slider_entry(group1, "เบรกกระทันหัน (km/h/s)", brake_var, 0, 200, step=1.0, is_float=False)

        # กลุ่ม 2: เข้าโค้งอันตราย
        group2 = ctk.CTkFrame(middle_params, border_width=2, border_color="#cc3333")
        group2.pack(fill="x", pady=(8,6))
        ctk.CTkLabel(group2, text="กลุ่ม 2: เข้าโค้งอันตราย", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=6, pady=(6,4))
        add_slider_entry(group2, "เข้าโค้งอันตราย k", k_var, 0.0, 999.9, step=0.1, is_float=True)
        add_slider_entry(group2, "ค่าคงที่ช่วงความเร็วต่ำ (W1)", w1_var, 0, 99, step=1.0, is_float=False)
        add_slider_entry(group2, "ช่วงความเร็วต่ำ (V1), km/h", v1_var, 0, 99, step=1.0, is_float=False)
        add_slider_entry(group2, "ค่าคงที่ช่วงความเร็วสูง (W2)", w2_var, 0, 99, step=1.0, is_float=False)
        add_slider_entry(group2, "ช่วงความเร็วสูง (V2), km/h", v2_var, 0, 99, step=1.0, is_float=False)

        def update_middle():
            for child in middle.winfo_children():
                child.pack_forget()
            mode_now = cmd_mode_var.get()
            if mode_now == "SET":
                middle_params.pack(fill="both", expand=True)
            else:
                # GET และ CLOSE: ปล่อยหน้ากลางโล่ง (ไม่แพ็กอะไรใน middle)
                pass

        # Right column - preview & actions
        ctk.CTkLabel(right, text="ผลลัพธ์คำสั่ง / คัดลอก", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(6,8))
        preview = ctk.CTkTextbox(right, width=340, height=220)
        preview.pack(pady=6)
        preview.configure(state="disabled")
        def _set_preview_th(text):
            preview.configure(state="normal")
            preview.delete("0.0", "end")
            preview.insert("0.0", text)
            preview.configure(state="disabled")
        # ข้อความเล็กใต้พรีวิว
        ctk.CTkLabel(right, text="ช่องผลลัพธ์เป็นแบบอ่านอย่างเดียว", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(2,6))
        btns = ctk.CTkFrame(right)
        btns.pack(pady=(6,4))
        ctk.CTkButton(btns, text="Copy Command", width=120, command=lambda: (self.clipboard_clear(), self.clipboard_append(preview.get("0.0", "end").strip()))).pack(side="left", padx=6)
        ctk.CTkButton(btns, text="Reset", width=120, command=lambda: reset_values()).pack(side="left", padx=6)

        # Generate command
        def render_preview():
            mode = cmd_mode_var.get()
            if mode == "SET":
                acc_i = max(0, min(200, int(round(float(acc_var.get())))))
                brake_i = max(0, min(200, int(round(float(brake_var.get())))))
                k_i = max(0, min(999, int(round(float(k_var.get())))))
                w1 = max(0, min(99, int(w1_var.get())))
                v1 = max(0, min(99, int(v1_var.get())))
                w2 = max(0, min(99, int(w2_var.get())))
                v2 = max(0, min(99, int(v2_var.get())))
                cmd = f"<EXTD800461400030003000501014{acc_i:03d}{brake_i:03d}{k_i:03d}{w1:02d}{v1:02d}{w2:02d}{v2:02d}>"
            elif mode == "GET":
                cmd = "<EXTD8804600>"
            else:
                cmd = "<EXTD800461400000000000000000000>"
            _set_preview_th(cmd)

        def reset_values():
            acc_var.set(1.0); brake_var.set(1.0)
            k_var.set(5.0); w1_var.set(16); v1_var.set(20); w2_var.set(6); v2_var.set(80)
            cmd_mode_var.set("GET")
            device_var.set("DTRACK")
            render_preview()
            update_middle()

        # Bind changes
        cb_device.configure(command=lambda v: render_preview())
        for rb in left.winfo_children():
            if isinstance(rb, ctk.CTkRadioButton):
                rb.configure(command=lambda: (render_preview(), update_middle()))

        # initial render
        render_preview()
        update_middle()

        # register Threshold page
        self.pages["threshold"] = page_th
        self.notebook.add(page_th, text="HA/HD/HC (Threshold)")

        # Quick Cmd page: left menu, right preview
        page_q = ctk.CTkFrame(self.notebook)

        # layout
        left_q = ctk.CTkFrame(page_q, width=320)
        right_q = ctk.CTkFrame(page_q)
        left_q.grid(row=0, column=0, sticky="nsew", padx=(8, 12), pady=8)
        right_q.grid(row=0, column=1, sticky="nsew", padx=(0, 8), pady=8)
        page_q.grid_columnconfigure(0, weight=1)
        page_q.grid_columnconfigure(1, weight=3)
        page_q.grid_rowconfigure(0, weight=1)

        # preview area
        right_header = ctk.CTkLabel(right_q, text="ปรับค่า / พรีวิว / คัดลอก", font=ctk.CTkFont(size=16, weight="bold"))
        right_header.pack(anchor="w", pady=(6,8))
        # dynamic small section title for simple topics (e.g., Reset)
        fix_label = ctk.CTkLabel(right_q, text="คำสั่ง (fix)", font=ctk.CTkFont(size=14))
        fix_label.pack_forget()
        preview_q = ctk.CTkTextbox(right_q, width=780, height=240)
        preview_q.pack(pady=6, fill="x")
        preview_q.configure(state="disabled")
        btn_q = ctk.CTkButton(right_q, text="Copy คำสั่ง", width=140, command=lambda: (self.clipboard_clear(), self.clipboard_append(preview_q.get("0.0", "end").strip())))
        btn_q.pack(anchor="e", pady=(6,2))

        def set_preview(text: str):
            preview_q.configure(state="normal")
            preview_q.delete("0.0", "end")
            preview_q.insert("0.0", text)
            preview_q.configure(state="disabled")

        # default command
        set_preview("<EXT00ARMRST>")

        # Image rotate/flip controls (hidden by default)
        image_frame = ctk.CTkFrame(right_q)
        ctk.CTkLabel(image_frame, text="หมุน/กลับภาพ DVR (image set)", font=ctk.CTkFont(size=14)).grid(row=0, column=0, columnspan=2, sticky="w", pady=(8,4))

        device_var = tk.StringVar(value="DTRACK-AI")
        ctk.CTkLabel(image_frame, text="อุปกรณ์", font=ctk.CTkFont(size=13)).grid(row=1, column=0, padx=0, pady=(6,2), sticky="w")
        device_cb = ctk.CTkComboBox(image_frame, variable=device_var, values=["DTRACK-AI","DTRACK-4AI","DTRACK-8AI"], width=220, command=lambda _: update_image_preview())
        device_cb.grid(row=1, column=1, padx=(8,0), pady=(6,2), sticky="w")

        channel_var = tk.StringVar(value="1")
        ctk.CTkLabel(image_frame, text="กล้อง (Channel)", font=ctk.CTkFont(size=13)).grid(row=2, column=0, padx=0, pady=(6,2), sticky="w")
        channel_cb = ctk.CTkComboBox(image_frame, variable=channel_var, values=[str(i) for i in range(1,9)], width=140, command=lambda _: update_image_preview())
        channel_cb.grid(row=2, column=1, padx=(8,0), pady=(6,2), sticky="w")

        mode_var = tk.StringVar(value="0 : ปกติ")
        ctk.CTkLabel(image_frame, text="โหมดภาพ", font=ctk.CTkFont(size=13)).grid(row=3, column=0, padx=0, pady=(6,2), sticky="w")
        mode_cb = ctk.CTkComboBox(image_frame, variable=mode_var, values=["0 : ปกติ","1 : หมุนซ้าย-ขวา","2 : หมุนบน-ล่าง","3 : ซ้าย-ขวาและบน-ล่าง"], width=220, command=lambda _: update_image_preview())
        mode_cb.grid(row=3, column=1, padx=(8,0), pady=(6,2), sticky="w")

        image_frame.grid_columnconfigure(0, weight=0)
        image_frame.grid_columnconfigure(1, weight=1)

        device_codes_img = {"DTRACK":"4U","DTRACK-AI":"4U","DTRACK-4AI":"4U","DTRACK-8AI":"4U","ADAS":"27","DMS":"41"}
        base_params = [255, 56, 136, 144]

        def update_image_preview():
            code = device_codes_img.get(device_var.get(), "xx")
            ch = channel_var.get().strip() or "1"
            try:
                ch_int = int(ch)
            except:
                ch_int = 1
            mode_label = mode_var.get()
            try:
                mode_val = int(mode_label.split(":", 1)[0].strip())
            except:
                mode_val = 0
            params = f"{base_params[0]} {base_params[1]} {base_params[2]} {base_params[3]} {mode_val}"
            set_preview(f"<EXT00HEXT{code}/dvr/bin/bsjctl image set {ch_int} {params}>")

        image_frame.pack_forget()
        def hide_all_panels():
            try:
                term_frame.pack_forget()
            except Exception:
                pass
            try:
                image_frame.pack_forget()
            except Exception:
                pass
            try:
                fix_label.pack_forget()
            except Exception:
                pass
        def show_image_set():
            hide_all_panels()
            # secondary title for Image Set page
            fix_label.configure(text="หมุน/กลับภาพบน DVR (image set)")
            # place small title and controls above preview
            fix_label.pack(anchor="w", pady=(6,2), before=preview_q)
            image_frame.pack(anchor="w", fill="x", pady=(6,2), before=preview_q)
            update_image_preview()

        # left menu buttons
        def mk_button(parent, label, cmd_builder):
            def on_click():
                hide_all_panels()
                result = cmd_builder()
                if isinstance(result, str):
                    set_preview(result)
            b = ctk.CTkButton(parent, text=label, width=260, command=on_click)
            b.pack(pady=6)
            return b

        # SPBSJ: bind terminal number to IP (example)
        # SPBSJ input on right, hidden by default
        term_var = tk.StringVar()
        term_frame = ctk.CTkFrame(right_q)
        ctk.CTkLabel(term_frame, text="เลข Terminal 11 หลัก", font=ctk.CTkFont(size=13)).pack(anchor="w", pady=(6,2))
        entry_term = ctk.CTkEntry(term_frame, textvariable=term_var, placeholder_text="กรอกเลข Terminal 11 หลัก")
        entry_term.pack(anchor="w", pady=(2,8), ipadx=120)
        ctk.CTkButton(term_frame, text="สร้างคำสั่ง SPBSJ", width=200, command=lambda: set_preview(spbsj_cmd())).pack(anchor="w", pady=(2,8))
        term_frame.pack_forget()
        entry_term.bind("<Return>", lambda e: set_preview(spbsj_cmd()))
        # sanitize input: digits only, max length 11
        def _sanitize_term_var(*_):
            v = term_var.get()
            digits = "".join(ch for ch in v if ch.isdigit())[:11]
            if digits != v:
                term_var.set(digits)
        term_var.trace_add("write", _sanitize_term_var)

        def show_spbsj():
            hide_all_panels()
            # secondary title for SPBSJ page
            fix_label.configure(text="ผูก Terminal")
            # place above terminal input by stacking both before preview
            fix_label.pack(anchor="w", pady=(6,2), before=preview_q)
            term_frame.pack(anchor="w", pady=(2,8), before=preview_q)
            return "กรุณากรอกเลข Terminal 11 หลักแล้วกด Enter หรือปุ่มสร้างคำสั่ง"

        def spbsj_cmd():
            t = term_var.get().strip()
            if len(t) == 11 and t.isdigit():
                # Format: <SPBSJ*P:BSJGPS*N:XXXXXXXXXXX*D:043.255.107.041,7788>
                return f"<SPBSJ*P:BSJGPS*N:{t}*D:043.255.107.041,7788>"
            else:
                return "กรุณาใส่เลข 11 หลัก (0–9) เพื่อสร้างคำสั่ง SPBSJ"

        # Build left-side action group
        ctk.CTkLabel(left_q, text="คำสั่งเมื่ออปกรณ์ไม่อัพเดต", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", pady=(6,8))
        def show_reset():
            hide_all_panels()
            # keep main header on top; show small title directly below it, above preview
            fix_label.configure(text="คำสั่ง (fix)")
            fix_label.pack(anchor="w", pady=(6,2), before=preview_q)
            set_preview("<EXT00ARMRST>")

        mk_button(left_q, "Restart อุปกรณ์", show_reset)
        mk_button(left_q, "สร้างคำสั่ง <SPBSJ...>", show_spbsj)
        ctk.CTkLabel(left_q, text="คำสั่งเปิดเส้นของการตั้งค่า BSD", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", pady=(14,2))
        # show small 'fix' title for simple queries
        def show_bsd_get():
            fix_label.configure(text="คำสั่ง (fix)")
            fix_label.pack(anchor="w", pady=(6,2), before=preview_q)
            return "<EXT00HEXT27/dvr/bin/bsjctl bsdDraw get>"
        def show_bsd_close_lines():
            fix_label.configure(text="คำสั่ง (fix)")
            fix_label.pack(anchor="w", pady=(6,2), before=preview_q)
            return "<EXT00HEXT35/dvr/bin/bsjctl bsdDraw set 3 0 0 0>"
        def show_bsd_close_algo():
            fix_label.configure(text="คำสั่ง (fix)")
            fix_label.pack(anchor="w", pady=(6,2), before=preview_q)
            return "<EXT00HEXT44/dvr/bin/bsjctl aisupport set 1 1 0 0;reboot>"
        mk_button(left_q, "Get ค่าที่เซตไว้", show_bsd_get)
        mk_button(left_q, "ปิดเส้น BSD", show_bsd_close_lines)
        mk_button(left_q, "ปิด Algorithm BSD", show_bsd_close_algo)
        ctk.CTkLabel(left_q, text="คำสั่งหมุน/กลับภาพ DVR", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", pady=(14,2))
        mk_button(left_q, "หมุน/กลับภาพ (image set)", show_image_set)
        ctk.CTkLabel(left_q, text="คำสั่งพื้นฐาน", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", pady=(14,2))
        def show_version():
            fix_label.configure(text="คำสั่ง (fix)")
            fix_label.pack(anchor="w", pady=(6,2), before=preview_q)
            return "<EXT00HEXT19/dvr/bin/bsjctl ver>"
        def show_device_info():
            fix_label.configure(text="คำสั่ง (fix)")
            fix_label.pack(anchor="w", pady=(6,2), before=preview_q)
            return "<CKBSJ>"
        mk_button(left_q, "ดู Version ของอุปกรณ์", show_version)
        mk_button(left_q, "ดูข้อมูลของอุปกรณ์", show_device_info)


        # register tab
        self.pages["quick"] = page_q
        self.notebook.add(page_q, text="คำสั่งหลัก (Quick Cmd)")

    def show_page(self, name):
        # helper to programmatically select a tab by page name
        if name in self.pages:
            try:
                self.notebook.select(self.pages[name])
            except Exception:
                # fallback to selecting by index
                idx = list(self.pages.keys()).index(name)
                self.notebook.select(idx)


if __name__ == "__main__":
    app = App()
    app.mainloop()
