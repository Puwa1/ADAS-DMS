import customtkinter as ctk
import tkinter as tk

def build_hahd_quick(app):
    page_th = ctk.CTkFrame(app.notebook)
    SMALL_FONT = ctk.CTkFont(size=12)
    SMALL_COLOR = "#2b6cb0"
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
    ctk.CTkLabel(left, text="โหมดคำสั่ง (HA/HD/HC)", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(6,8))
    cmd_mode_var = tk.StringVar(value="GET")
    ctk.CTkRadioButton(left, text="GET ค่าปัจจุบัน", variable=cmd_mode_var, value="GET").pack(anchor="w", pady=4)
    ctk.CTkRadioButton(left, text="SET กำหนดค่าใหม่", variable=cmd_mode_var, value="SET").pack(anchor="w", pady=4)
    ctk.CTkRadioButton(left, text="CLOSE ปรับหรี่/ปิด", variable=cmd_mode_var, value="CLOSE").pack(anchor="w", pady=4)
    ctk.CTkLabel(left, text="GET: อ่านค่า HA/HD/HC ปัจจุบัน • SET: ตั้งค่าใหม่ • CLOSE: ปรับหรี่/ปิดฟังก์ชัน", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(2,8))
    ctk.CTkLabel(left, text="เลือกอุปกรณ์", font=ctk.CTkFont(size=14)).pack(anchor="w", pady=(12,2))
    device_var = tk.StringVar(value="DTRACK")
    cb_device = ctk.CTkComboBox(left, values=["DTRACK", "DTRACK-AI", "DTRACK-4AI", "DTRACK-8AI"], variable=device_var, width=220, state="readonly")
    cb_device.pack(pady=4)
    ctk.CTkLabel(left, text="เลือกอุปกรณ์สำหรับสร้างคำสั่ง (รหัสจะเปลี่ยนตามรุ่น)", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(2,8))
    middle_params = ctk.CTkScrollableFrame(middle)
    middle_info = ctk.CTkFrame(middle)
    ctk.CTkLabel(middle_info, text="โหมดนี้อ่านค่า/สั่งปิด ไม่มีการตั้งค่า", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(6,4))
    ctk.CTkLabel(middle_info, text="เลือก GET หรือ CLOSE จะไม่มีพารามิเตอร์ให้ปรับ ในขวาจะโชว์คำสั่งที่ใช้", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(0,8))
    ctk.CTkLabel(middle_params, text="กำหนดค่าพารามิเตอร์ (SET)", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(6,8))
    ctk.CTkLabel(middle_params, text="ปรับตามหัวข้อ: กลุ่ม 1 (เกณฑ์เร็ว/เบรก) • กลุ่ม 2 (เข้าโค้งอันตราย)", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(0,8))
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
    group1 = ctk.CTkFrame(middle_params, border_width=2, border_color="#cc3333")
    group1.pack(fill="x", pady=(8,6))
    ctk.CTkLabel(group1, text="กลุ่ม 1: เกณฑ์เร็ว/เบรก", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", padx=6, pady=(6,4))
    add_slider_entry(group1, "ออกตัวกระชาก (km/h/s)", acc_var, 0, 200, step=1.0, is_float=False)
    add_slider_entry(group1, "เบรกกระทันหัน (km/h/s)", brake_var, 0, 200, step=1.0, is_float=False)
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
            pass
    ctk.CTkLabel(right, text="ผลลัพธ์คำสั่ง / คัดลอก", font=ctk.CTkFont(size=16, weight="bold")).pack(anchor="w", pady=(6,8))
    preview = ctk.CTkTextbox(right, width=340, height=220)
    preview.pack(pady=6)
    preview.configure(state="disabled")
    def _set_preview_th(text):
        preview.configure(state="normal")
        preview.delete("0.0", "end")
        preview.insert("0.0", text)
        preview.configure(state="disabled")
    ctk.CTkLabel(right, text="ช่องผลลัพธ์เป็นแบบอ่านอย่างเดียว", font=SMALL_FONT, text_color=SMALL_COLOR).pack(anchor="w", pady=(2,6))
    btns = ctk.CTkFrame(right)
    btns.pack(pady=(6,4))
    ctk.CTkButton(btns, text="Copy Command", width=120, command=lambda: (app.clipboard_clear(), app.clipboard_append(preview.get("0.0", "end").strip()))).pack(side="left", padx=6)
    ctk.CTkButton(btns, text="Reset", width=120, command=lambda: reset_values()).pack(side="left", padx=6)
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
    cb_device.configure(command=lambda v: render_preview())
    for rb in left.winfo_children():
        if isinstance(rb, ctk.CTkRadioButton):
            rb.configure(command=lambda: (render_preview(), update_middle()))
    render_preview()
    update_middle()
    app.pages["threshold"] = page_th
    app.notebook.add(page_th, text="HA/HD/HC (Threshold)")

    page_q = ctk.CTkFrame(app.notebook)
    left_q = ctk.CTkFrame(page_q, width=320)
    right_q = ctk.CTkFrame(page_q)
    left_q.grid(row=0, column=0, sticky="nsew", padx=(8, 12), pady=8)
    right_q.grid(row=0, column=1, sticky="nsew", padx=(0, 8), pady=8)
    page_q.grid_columnconfigure(0, weight=1)
    page_q.grid_columnconfigure(1, weight=3)
    page_q.grid_rowconfigure(0, weight=1)
    right_header = ctk.CTkLabel(right_q, text="ปรับค่า / พรีวิว / คัดลอก", font=ctk.CTkFont(size=16, weight="bold"))
    right_header.pack(anchor="w", pady=(6,8))
    fix_label = ctk.CTkLabel(right_q, text="คำสั่ง (fix)", font=ctk.CTkFont(size=14))
    fix_label.pack_forget()
    preview_q = ctk.CTkTextbox(right_q, width=780, height=240)
    preview_q.pack(pady=6, fill="x")
    preview_q.configure(state="disabled")
    btn_q = ctk.CTkButton(right_q, text="Copy คำสั่ง", width=140, command=lambda: (app.clipboard_clear(), app.clipboard_append(preview_q.get("0.0", "end").strip())))
    btn_q.pack(anchor="e", pady=(6,2))
    def set_preview(text: str):
        preview_q.configure(state="normal")
        preview_q.delete("0.0", "end")
        preview_q.insert("0.0", text)
        preview_q.configure(state="disabled")
    set_preview("<EXT00ARMRST>")
    image_frame = ctk.CTkFrame(right_q)
    ctk.CTkLabel(image_frame, text="หมุน/กลับภาพ DVR (image set)", font=ctk.CTkFont(size=14)).grid(row=0, column=0, columnspan=2, sticky="w", pady=(8,4))
    device_var = tk.StringVar(value="DTRACK-AI")
    ctk.CTkLabel(image_frame, text="อุปกรณ์", font=ctk.CTkFont(size=13)).grid(row=1, column=0, padx=0, pady=(6,2), sticky="w")
    device_cb = ctk.CTkComboBox(image_frame, variable=device_var, values=["DTRACK-AI","DTRACK-4AI","DTRACK-8AI"], width=220, state="readonly", command=lambda _: update_image_preview())
    device_cb.grid(row=1, column=1, padx=(8,0), pady=(6,2), sticky="w")
    channel_var = tk.StringVar(value="1")
    ctk.CTkLabel(image_frame, text="กล้อง (Channel)", font=ctk.CTkFont(size=13)).grid(row=2, column=0, padx=0, pady=(6,2), sticky="w")
    channel_cb = ctk.CTkComboBox(image_frame, variable=channel_var, values=[str(i) for i in range(1,9)], width=140, state="readonly", command=lambda _: update_image_preview())
    channel_cb.grid(row=2, column=1, padx=(8,0), pady=(6,2), sticky="w")
    mode_var = tk.StringVar(value="0 : ปกติ")
    ctk.CTkLabel(image_frame, text="โหมดภาพ", font=ctk.CTkFont(size=13)).grid(row=3, column=0, padx=0, pady=(6,2), sticky="w")
    mode_cb = ctk.CTkComboBox(image_frame, variable=mode_var, values=["0 : ปกติ","1 : หมุนซ้าย-ขวา","2 : หมุนบน-ล่าง","3 : ซ้าย-ขวาและบน-ล่าง"], width=220, state="readonly", command=lambda _: update_image_preview())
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
        fix_label.configure(text="หมุน/กลับภาพบน DVR (image set)")
        fix_label.pack(anchor="w", pady=(6,2), before=preview_q)
        image_frame.pack(anchor="w", fill="x", pady=(6,2), before=preview_q)
        update_image_preview()
    def mk_button(parent, label, cmd_builder):
        def on_click():
            hide_all_panels()
            result = cmd_builder()
            if isinstance(result, str):
                set_preview(result)
        b = ctk.CTkButton(parent, text=label, width=260, command=on_click)
        b.pack(pady=6)
        return b
    term_var = tk.StringVar()
    term_frame = ctk.CTkFrame(right_q)
    ctk.CTkLabel(term_frame, text="เลข Terminal 11 หลัก", font=ctk.CTkFont(size=13)).pack(anchor="w", pady=(6,2))
    entry_term = ctk.CTkEntry(term_frame, textvariable=term_var, placeholder_text="กรอกเลข Terminal 11 หลัก")
    entry_term.pack(anchor="w", pady=(2,8), ipadx=120)
    ctk.CTkButton(term_frame, text="สร้างคำสั่ง SPBSJ", width=200, command=lambda: set_preview(spbsj_cmd())).pack(anchor="w", pady=(2,8))
    term_frame.pack_forget()
    entry_term.bind("<Return>", lambda e: set_preview(spbsj_cmd()))
    def _sanitize_term_var(*_):
        v = term_var.get()
        digits = "".join(ch for ch in v if ch.isdigit())[:11]
        if digits != v:
            term_var.set(digits)
    term_var.trace_add("write", _sanitize_term_var)
    def show_spbsj():
        hide_all_panels()
        fix_label.configure(text="ผูก Terminal")
        fix_label.pack(anchor="w", pady=(6,2), before=preview_q)
        term_frame.pack(anchor="w", pady=(2,8), before=preview_q)
        return "กรุณากรอกเลข Terminal 11 หลักแล้วกด Enter หรือปุ่มสร้างคำสั่ง"
    def spbsj_cmd():
        t = term_var.get().strip()
        if len(t) == 11 and t.isdigit():
            return f"<SPBSJ*P:BSJGPS*N:{t}*D:043.255.107.041,7788>"
        else:
            return "กรุณาใส่เลข 11 หลัก (0–9) เพื่อสร้างคำสั่ง SPBSJ"
    ctk.CTkLabel(left_q, text="คำสั่งเมื่ออปกรณ์ไม่อัพเดต", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", pady=(6,8))
    def show_reset():
        hide_all_panels()
        fix_label.configure(text="คำสั่ง (fix)")
        fix_label.pack(anchor="w", pady=(6,2), before=preview_q)
        set_preview("<EXT00ARMRST>")
    mk_button(left_q, "Restart อุปกรณ์", show_reset)
    mk_button(left_q, "สร้างคำสั่ง <SPBSJ...>", show_spbsj)
    ctk.CTkLabel(left_q, text="คำสั่งเปิดเส้นของการตั้งค่า BSD", font=ctk.CTkFont(size=14, weight="bold")).pack(anchor="w", pady=(14,2))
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
    app.pages["quick"] = page_q
    app.notebook.add(page_q, text="คำสั่งหลัก (Quick Cmd)")
