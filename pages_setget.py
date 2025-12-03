import customtkinter as ctk
import tkinter as tk

def build_setget(app):
    page_set = ctk.CTkFrame(app.notebook)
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

    ctk.CTkLabel(left, text="โหมดคำสั่ง", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(6,8))
    ctk.CTkLabel(left, text="เลือกหัวข้อ SET / GET").pack(anchor="w")
    setget_mode = tk.StringVar(value="SET (สร้างคำสั่งตั้งค่า)")
    setget_cb = ctk.CTkComboBox(left, values=["SET (สร้างคำสั่งตั้งค่า)", "GET (สร้างคำสั่งอ่านค่า)"], width=280, variable=setget_mode, state="readonly",
                                 command=lambda v: (compose_cmd() if v.startswith("SET") else app.show_page("get")))
    setget_cb.pack(anchor="w", pady=6, fill="x")
    ctk.CTkLabel(left, text="ชนิดและเหตุการณ์", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(6,8))
    ctk.CTkLabel(left, text="Type").pack(anchor="w", pady=(6,2))
    cb_type = ctk.CTkComboBox(left, values=["dms", "adas"], width=220, state="readonly")
    cb_type.set("dms")
    cb_type.pack(pady=4)

    ctk.CTkLabel(left, text="Event").pack(anchor="w", pady=(8,2))
    dms_events = ["1 : Eyes Close", "2 : Call (Phone)", "3 : Smoke", "4 : Distraction",
                  "5 : Driver Abnormal", "6 : Yawn", "7 : Infrared Blocking", "8 : occlusion", "10 : Safety belt"]
    adas_events = ["1 : Forward Collison", "2 : Lane deviation", "3 : Vehicle distance too close", "4 : pedestrain collison"]
    cb_event = ctk.CTkComboBox(left, values=dms_events, width=220, state="readonly")
    cb_event.set(dms_events[0])
    cb_event.pack(pady=4)
    SMALL_FONT = ctk.CTkFont(size=12)
    SMALL_COLOR = "#2b6cb0"
    ctk.CTkLabel(left, text="เลือกชนิด DMS/ADAS และเหตุการณ์ที่ต้องการตั้งค่า", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(8,2))

    ctk.CTkLabel(left, text="เสียงแจ้งเตือน (ตัวเลือกเสริม)",font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(10,2))
    ctk.CTkLabel(left, text="เลือกการตั้งค่าเสียง",font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(11,2))
    cb_alert = ctk.CTkComboBox(left, values=["- ไม่ใช่ -", "ปรับระดับเสียงระบบ", "ปรับระดับเสียงแจ้งเตือน DMS/ADAS","ส่งเสียงผ่าน TTS","ส่งเสียงผ่าน ADAS"], width=220, state="readonly")
    cb_alert.set("- ไม่ใช่ -")
    cb_alert.pack(pady=4)

    ctk.CTkLabel(middle, text="พารามิเตอร์ (ปรับค่าได้เป็นส่วนๆ)", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(6,8))
    alg_voice = ctk.CTkFrame(middle)
    alg_voice.pack(fill="x", pady=6)
    ctk.CTkLabel(alg_voice, text="Algorithm & Voice", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w")
    row1 = ctk.CTkFrame(alg_voice); row1.pack(fill="x", pady=(6,2))
    ctk.CTkLabel(row1, text="Algorithm", width=120).pack(side="left", padx=6)
    algorithm_var = tk.StringVar(value="-1")
    algorithm_cb = ctk.CTkComboBox(row1, values=["ค่าคงเดิม (-1)", "เปิด (1)", "ปิด (0)"], width=220, state="readonly")
    algorithm_cb.set("ค่าคงเดิม (-1)"); algorithm_cb.pack(side="left", padx=6)
    row2 = ctk.CTkFrame(alg_voice); row2.pack(fill="x", pady=(6,2))
    ctk.CTkLabel(row2, text="Voice Alarm", width=120).pack(side="left", padx=6)
    voice_var = tk.StringVar(value="-1")
    voice_cb = ctk.CTkComboBox(row2, values=["ค่าคงเดิม (-1)", "เปิด (1)", "ปิด (0)"], width=220, state="readonly")
    voice_cb.set("ค่าคงเดิม (-1)"); voice_cb.pack(side="left", padx=6)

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
    ctk.CTkLabel(speed_group, text="กม./ชม.", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="e", padx=6)
    ctk.CTkLabel(speed_group, text="โหมด \"ปรับค่าได้\" ตั้งค่าได้ตั้งแต่ 0 ถึง 200. โหมด \"ค่าคงเดิม\" จะดึงค่าปัจจุบันจากอุปกรณ์.", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(2,6))
    def _on_speed_slider(value):
        speed_val.set(int(value))
        speed_entry.delete(0, "end"); speed_entry.insert(0, str(speed_val.get()))
        compose_cmd()
    speed_slider.configure(command=_on_speed_slider)

    sens_group = ctk.CTkFrame(middle)
    sens_group.pack(fill="x", pady=6)
    ctk.CTkLabel(sens_group, text="Sensitivity", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w")
    ctk.CTkLabel(sens_group, text="Sensitivity", width=120).pack(anchor="w")
    sens_options_dms = ["ค่าคงเดิม (-1)", "HIGH (1)", "Medium (2)", "Low (3)"]
    sens_options_adas = ["ค่าคงเดิม (-1)", "HIGH (1)", "Medium High (4)", "Medium (2)", "Medium Low (5)", "Low (3)"]
    sensitivity_cb = ctk.CTkComboBox(sens_group, values=sens_options_dms, width=220, state="readonly")
    sensitivity_cb.set("ค่าคงเดิม (-1)"); sensitivity_cb.pack(anchor="w", pady=(4,2))
    ctk.CTkLabel(sens_group, text="เลือก \"ค่าคงเดิม\" เพื่อคงค่าจากอุปกรณ์ หรือกำหนดระดับความไวที่ต้องการ.", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(2,6))

    timing_group = ctk.CTkFrame(middle)
    timing_group.pack(fill="x", pady=6)
    ctk.CTkLabel(timing_group, text="Timing", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w")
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
    ctk.CTkLabel(timing_group, text="มิลลิวินาที", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="e", padx=6)
    ctk.CTkLabel(timing_group, text="โหมด \"ปรับค่าได้\" ตั้งค่าได้ตั้งแต่ 0 ถึง 10000. โหมด \"ค่าคงเดิม\" จะดึงค่าปัจจุบันจากอุปกรณ์.", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(2,6))
    def _on_ad_slider(value):
        ad_val.set(int(value))
        ad_entry.delete(0, "end"); ad_entry.insert(0, str(ad_val.get()))
        compose_cmd()
    ad_slider.configure(command=_on_ad_slider)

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
    ctk.CTkLabel(timing_group, text="วินาที", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="e", padx=6)
    ctk.CTkLabel(timing_group, text="โหมด \"ปรับค่าได้\" ตั้งค่าได้ตั้งแต่ 0 ถึง 3600. โหมด \"ค่าคงเดิม\" จะดึงค่าปัจจุบันจากอุปกรณ์.", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(2,6))
    def _on_ai_slider(value):
        ai_val.set(int(value))
        ai_entry.delete(0, "end"); ai_entry.insert(0, str(ai_val.get()))
        compose_cmd()
    ai_slider.configure(command=_on_ai_slider)

    ctk.CTkLabel(right, text="พรีวิวคำสั่ง / คัดลอก", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(6,8))
    preview = ctk.CTkTextbox(right, width=340, height=260)
    preview.pack(pady=6)
    preview.configure(state="disabled")
    def _update_preview(text):
        preview.configure(state="normal")
        preview.delete("0.0", "end")
        preview.insert("0.0", text)
        preview.configure(state="disabled")
    ctk.CTkLabel(right, text="ช่องผลลัพธ์เป็นแบบอ่านอย่างเดียว", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(2,6))
    btn_frame = ctk.CTkFrame(right)
    btn_frame.pack(pady=(6,4))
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
    ctk.CTkButton(btn_frame, text="Copy Full", width=120, command=lambda: (app.clipboard_clear(), app.clipboard_append(preview.get("0.0", "end").strip()))).pack(side="left", padx=6)
    ctk.CTkButton(btn_frame, text="Reset", width=120, command=reset_setget).pack(side="left", padx=6)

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
        pass
    compose_cmd()

    app.pages["set"] = page_set
    app.notebook.add(page_set, text="คำสั่ง (SET/GET)")

    page_get = ctk.CTkFrame(app.notebook)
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
                    command=lambda v: (app.show_page("set") if v.startswith("SET") else _compose_get())).pack(anchor="w", pady=6, fill="x")
    ctk.CTkLabel(left_g, text="สร้างคำสั่ง GET (alarmId = 255)", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(10,6))
    ctk.CTkLabel(left_g, text="Type").pack(anchor="w", pady=(6,2))
    cb_type_get = ctk.CTkComboBox(left_g, values=["dms", "adas"], width=220, state="readonly")
    cb_type_get.set("adas"); cb_type_get.pack(pady=4)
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
        ev_id = 255
        cmd = f"<EXT00HEXT41/dvr/bin/bsjctl alarmSetting get {t} {ev_id}>"
        _update_get(cmd)
    ctk.CTkButton(right_g, text="Copy GET", width=120, command=lambda: (app.clipboard_clear(), app.clipboard_append(preview_get.get("0.0", "end").strip()))).pack(anchor="e", pady=(4,2))
    ctk.CTkLabel(right_g, text="GET ฟิกซ์ alarmId = 255 เพื่ออ่านค่าทั้งหมดจากอุปกรณ์ เลือกได้เฉพาะ Type (dms/adas).", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(8,4))
    cb_type_get.configure(command=lambda _: _compose_get())
    _compose_get()
    app.pages["get"] = page_get
    app.notebook.add(page_get, text="คำสั่งอ่านค่า (GET)")
