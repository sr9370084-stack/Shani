import os
import struct
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

class ShaniPixelMaster:
    def __init__(self, root):
        self.root = root
        self.root.title("Shani Pixel Master (20-Port)")
        self.root.geometry("540x520")
        self.root.resizable(False, False)
        self.root.configure(bg="#f1f5f9")

        self.input_file = tk.StringVar()
        self.ports_var = tk.StringVar(value="20")
        self.leds_var = tk.StringVar(value="50")
        self.color_var = tk.StringVar(value="GRB")
        self.chip_var = tk.StringVar(value="W25Q64 (8 MB)")
        self.format_var = tk.StringVar(value="K69008D Exact 1024B Header + RGB (8MB)")
        self.port_map_var = tk.StringVar(value="Standard (1-8, 9-16, 17-20)")
        self.wiring_var = tk.StringVar(value="Top-to-Bottom (Parallel)")

        self.build_ui()

    def build_ui(self):
        header = tk.Frame(self.root, bg="#0f172a", pady=12)
        header.pack(fill="x")
        tk.Label(
            header,
            text="Shani Pixel Master",
            font=("Segoe UI", 13, "bold"),
            fg="white",
            bg="#0f172a",
        ).pack()
        tk.Label(
            header,
            text="For K69008D / ATmega16A (20-Port Parallel Board)",
            font=("Segoe UI", 9),
            fg="#94a3b8",
            bg="#0f172a",
        ).pack()

        frame = tk.Frame(self.root, bg="#f1f5f9", padx=20, pady=15)
        frame.pack(fill="both", expand=True)

        tk.Label(
            frame,
            text="1. Select LEDEdit 2014 (.led) File:",
            font=("Segoe UI", 10, "bold"),
            bg="#f1f5f9",
        ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 5))

        file_row = tk.Frame(frame, bg="#f1f5f9")
        file_row.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(0, 12))
        tk.Entry(
            file_row,
            textvariable=self.input_file,
            width=44,
            font=("Segoe UI", 9),
            state="readonly",
        ).pack(side="left", padx=(0, 8), ipady=3)
        tk.Button(
            file_row,
            text="Browse...",
            command=self.browse_file,
            bg="#2563eb",
            fg="white",
            font=("Segoe UI", 9, "bold"),
            padx=12,
            relief="flat",
        ).pack(side="left")

        tk.Label(
            frame, text="Controller Format:", font=("Segoe UI", 10, "bold"), bg="#f1f5f9"
        ).grid(row=2, column=0, sticky="w", pady=5)
        ttk.Combobox(
            frame,
            textvariable=self.format_var,
            values=[
                "K69008D Exact 1024B Header + RGB (8MB)",
                "Raw Parallel Bit-Packed (No Header)",
            ],
            state="readonly",
            width=30,
        ).grid(row=2, column=1, sticky="e", pady=5)

        tk.Label(frame, text="Total Ports:", font=("Segoe UI", 10), bg="#f1f5f9").grid(
            row=3, column=0, sticky="w", pady=5
        )
        tk.Entry(frame, textvariable=self.ports_var, width=33, font=("Segoe UI", 10)).grid(
            row=3, column=1, sticky="e", pady=5
        )

        tk.Label(frame, text="LEDs per Port:", font=("Segoe UI", 10), bg="#f1f5f9").grid(
            row=4, column=0, sticky="w", pady=5
        )
        tk.Entry(frame, textvariable=self.leds_var, width=33, font=("Segoe UI", 10)).grid(
            row=4, column=1, sticky="e", pady=5
        )

        tk.Label(
            frame, text="Color Order (WS2811/12):", font=("Segoe UI", 10), bg="#f1f5f9"
        ).grid(row=5, column=0, sticky="w", pady=5)
        ttk.Combobox(
            frame,
            textvariable=self.color_var,
            values=["GRB", "RGB", "BRG", "RBG"],
            state="readonly",
            width=30,
        ).grid(row=5, column=1, sticky="e", pady=5)

        tk.Label(frame, text="Flash Chip Size:", font=("Segoe UI", 10), bg="#f1f5f9").grid(
            row=6, column=0, sticky="w", pady=5
        )
        ttk.Combobox(
            frame,
            textvariable=self.chip_var,
            values=["W25Q64 (8 MB)", "W25Q32 (4 MB)", "W25Q16 (2 MB)"],
            state="readonly",
            width=30,
        ).grid(row=6, column=1, sticky="e", pady=5)

        tk.Label(frame, text="Board Port Order:", font=("Segoe UI", 10), bg="#f1f5f9").grid(
            row=7, column=0, sticky="w", pady=5
        )
        ttk.Combobox(
            frame,
            textvariable=self.port_map_var,
            values=[
                "Standard (1-8, 9-16, 17-20)",
                "Reversed (20 down to 1)",
                "K69008D Alt (8-15, 16-20, 1-7)",
            ],
            state="readonly",
            width=30,
        ).grid(row=7, column=1, sticky="e", pady=5)

        tk.Label(frame, text="Wiring Pattern:", font=("Segoe UI", 10), bg="#f1f5f9").grid(
            row=8, column=0, sticky="w", pady=5
        )
        ttk.Combobox(
            frame,
            textvariable=self.wiring_var,
            values=["Top-to-Bottom (Parallel)", "Zig-Zag (Snake)"],
            state="readonly",
            width=30,
        ).grid(row=8, column=1, sticky="e", pady=5)

        tk.Button(
            frame,
            text="Convert to Chip .BIN File",
            command=self.convert_file,
            bg="#16a34a",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            pady=8,
            relief="flat",
            cursor="hand2",
        ).grid(row=9, column=0, columnspan=2, sticky="ew", pady=(16, 8))

        self.status_label = tk.Label(
            frame,
            text="Ready. Select your LEDEdit 2014 .led file.",
            font=("Segoe UI", 9),
            fg="#475569",
            bg="#f1f5f9",
        )
        self.status_label.grid(row=10, column=0, columnspan=2)

    def browse_file(self):
        filename = filedialog.askopenfilename(
            title="Select LEDEdit 2014 .led File",
            filetypes=[("LEDEdit Files", "*.led"), ("All Files", "*.*")],
        )
        if filename:
            self.input_file.set(filename)
            size_kb = os.path.getsize(filename) / 1024
            self.status_label.config(
                text=f"File loaded: {os.path.basename(filename)} ({size_kb:.1f} KB)",
                fg="#0f172a",
            )

    def get_max_bytes(self):
        chip = self.chip_var.get()
        if "8 MB" in chip:
            return 8 * 1024 * 1024
        if "4 MB" in chip:
            return 4 * 1024 * 1024
        return 2 * 1024 * 1024

    def get_port_mapping(self, ports):
        mode = self.port_map_var.get()
        if "Reversed" in mode:
            return list(range(ports - 1, -1, -1))
        if "K69008D Alt" in mode and ports == 20:
            return list(range(7, 15)) + list(range(15, 20)) + list(range(0, 7))
        return list(range(ports))

    def detect_header_offset(self, data, raw_frame_size):
        for candidate in (1024, 512, 256, 128, 64, 0):
            if len(data) > candidate and (len(data) - candidate) % raw_frame_size == 0:
                return candidate
        return 512 if len(data) > 512 else 0

    def build_k69008d_header(self, ports, leds_per_port, total_frames):
        """Builds exact 1024-byte (0x400) header matching working K69008D chip dump."""
        header = bytearray(b"\xff" * 1024)
        # 0x000 - 0x0DF exact control table from working dump
        prefix = bytes.fromhex(
            "0029012D00C9007D00C801F400BA0096"
            "009600C9009600D1006C001000260064"
            "0014001400140014001400F200150075"
            "00FA0010004D00490011003200320032"
            "00320032003200320031003200320018"
            "0017008A0048006A0118001A00320014"
            "00140014001000100010001000100010"
            "00100010001000100010001000100010"
            "00100010001000100010001000100010"
            "00100010001000100010001000100010"
            "00100010001000100010001000100010"
            "00100010001000100010001000100010"
            "0010001000100010"
            "32FF14FF32FF14FF03E804FF01FF00FF"
            "00FF32FF"
        )
        header[0 : len(prefix)] = prefix
        # Update dynamic ports, leds_per_port, and total_pixels (Big Endian)
        total_pixels = ports * leds_per_port
        header[0xC8] = leds_per_port & 0xFF
        header[0xCA] = ports & 0xFF
        header[0xCC] = leds_per_port & 0xFF
        header[0xCE] = ports & 0xFF
        struct.pack_into(">H", header, 0xD0, total_pixels)
        header[0xDA] = leds_per_port & 0xFF

        # 0x100 - 0x163 single-effect playlist table (1 effect = 0x01)
        header[0x100] = 0x01
        header[0x101] = 0x01
        header[0x102] = 0x02

        # 0x200 - 0x263 LEDs count per slot
        header[0x200] = leds_per_port & 0xFF
        return header

    def reorder_rgb(self, r, g, b, color_order):
        if color_order == "GRB":
            return (g, r, b)
        if color_order == "BRG":
            return (b, r, g)
        if color_order == "RBG":
            return (r, b, g)
        return (r, g, b)
    def convert_file(self):
        in_path = self.input_file.get()
        if not in_path or not os.path.exists(in_path):
            messagebox.showerror("Error", "Select LEDEdit 2014 .led file first!")
            return

        try:
            ports = int(self.ports_var.get())
            leds_per_port = int(self.leds_var.get())
            if ports <= 0 or ports > 24 or leds_per_port <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Enter valid Ports (1-24) and LEDs count.")
            return

        out_path = filedialog.asksaveasfilename(
            title="Save Chip .BIN File",
            defaultextension=".bin",
            initialfile="W25Q64_20P.bin",
            filetypes=[("Binary Files", "*.bin")],
        )
        if not out_path:
            return

        try:
            self.status_label.config(text="Converting... Please wait.", fg="#2563eb")
            self.root.update()

            total_pixels = ports * leds_per_port
            raw_frame_size = total_pixels * 3
            max_chip_bytes = self.get_max_bytes()
            color_order = self.color_var.get()
            port_map = self.get_port_mapping(ports)
            zigzag = "Zig-Zag" in self.wiring_var.get()
            use_header_rgb = "K69008D Exact" in self.format_var.get()

            with open(in_path, "rb") as f:
                data = f.read()

            if len(data) < raw_frame_size:
                messagebox.showerror(
                    "File Too Small",
                    f"File size ({len(data)} bytes) is smaller than one frame ({raw_frame_size} bytes).",
                )
                self.status_label.config(text="Error: File too small.", fg="#dc2626")
                return

            header_size = self.detect_header_offset(data, raw_frame_size)
            payload = data[header_size:]
            total_frames = len(payload) // raw_frame_size

            if total_frames == 0:
                messagebox.showerror("Error", "No valid frames found in .led file.")
                self.status_label.config(text="Conversion failed.", fg="#dc2626")
                return

            output_data = bytearray()
            trimmed = False

            if use_header_rgb:
                usable_bytes = max_chip_bytes - 1024
                max_allowed_frames = usable_bytes // raw_frame_size
                if total_frames > max_allowed_frames:
                    total_frames = max_allowed_frames
                    trimmed = True

                output_data.extend(
                    self.build_k69008d_header(ports, leds_per_port, total_frames)
                )

                for frame_idx in range(total_frames):
                    offset = frame_idx * raw_frame_size
                    frame = payload[offset : offset + raw_frame_size]

                    for physical_p in range(ports):
                        logical_p = port_map[physical_p]
                        for led_idx in range(leds_per_port):
                            actual_led = (
                                (leds_per_port - 1 - led_idx)
                                if (zigzag and logical_p % 2 == 1)
                                else led_idx
                            )
                            pixel_index = (logical_p * leds_per_port) + actual_led
                            r = frame[pixel_index * 3]
                            g = frame[pixel_index * 3 + 1]
                            b = frame[pixel_index * 3 + 2]
                            output_data.extend(self.reorder_rgb(r, g, b, color_order))

                if len(output_data) < max_chip_bytes:
                    output_data.extend(b"\xff" * (max_chip_bytes - len(output_data)))
            else:
                parallel_frame_size = leds_per_port * 24 * 3
                max_allowed_frames = max_chip_bytes // parallel_frame_size
                if total_frames > max_allowed_frames:
                    total_frames = max_allowed_frames
                    trimmed = True

                for frame_idx in range(total_frames):
                    offset = frame_idx * raw_frame_size
                    frame = payload[offset : offset + raw_frame_size]

                    for led_idx in range(leds_per_port):
                        port_colors = []
                        for physical_p in range(ports):
                            logical_p = port_map[physical_p]
                            actual_led = (
                                (leds_per_port - 1 - led_idx)
                                if (zigzag and logical_p % 2 == 1)
                                else led_idx
                            )
                            pixel_index = (logical_p * leds_per_port) + actual_led

                            r = frame[pixel_index * 3]
                            g = frame[pixel_index * 3 + 1]
                            b = frame[pixel_index * 3 + 2]

                            c0, c1, c2 = self.reorder_rgb(r, g, b, color_order)
                            val = (c0 << 16) | (c1 << 8) | c2
                            port_colors.append(val)

                        for bit in range(23, -1, -1):
                            b0 = b1 = b2 = 0
                            for p in range(ports):
                                if (port_colors[p] >> bit) & 1:
                                    if p < 8:
                                        b0 |= 1 << p
                                    elif p < 16:
                                        b1 |= 1 << (p - 8)
                                    else:
                                        b2 |= 1 << (p - 16)
                            output_data.extend((b0, b1, b2))

            with open(out_path, "wb") as out:
                out.write(output_data)

            size_kb = len(output_data) / 1024
            size_mb = size_kb / 1024
            msg = (
                f"Chip .BIN file created!\n"
                f"Total Frames: {total_frames}\n"
                f"File Size: {size_kb:.1f} KB ({size_mb:.2f} MB)"
            )
            if trimmed:
                msg += "\n(Note: Trimmed to fit flash chip size)"

            self.status_label.config(
                text=f"Success! {total_frames} frames ({size_mb:.2f} MB)", fg="#16a34a"
            )
            messagebox.showinfo("Success", msg)

        except Exception as e:
            self.status_label.config(text="Error occurred.", fg="#dc2626")
            messagebox.showerror("Error", f"Error:\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ShaniPixelMaster(root)
    root.mainloop()
