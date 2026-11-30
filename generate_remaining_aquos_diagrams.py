import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle


def generate_use_case():
    plt.rcParams["font.family"] = "Segoe UI"
    fig, ax = plt.subplots(figsize=(17.5, 13.5), dpi=300)
    ax.set_xlim(0, 175)
    ax.set_ylim(0, 135)
    ax.axis("off")
    fig.patch.set_facecolor("#F8FAFC")

    # Header banner
    ax.add_patch(
        FancyBboxPatch(
            (5.0, 123.5),
            165.0,
            7.5,
            boxstyle="round,pad=0.4,rounding_size=0.8",
            facecolor="#0F172A",
            edgecolor="#1E293B",
            linewidth=1.2,
            zorder=2,
        )
    )
    ax.text(
        87.5,
        127.9,
        "USE CASE DIAGRAM - SISTEM PELAPORAN TEKNIS AQUOS PLATINUM",
        ha="center",
        va="center",
        fontsize=15,
        fontweight="bold",
        color="#FFFFFF",
        zorder=3,
    )
    ax.text(
        87.5,
        125.2,
        "Pemodelan Fungsional Platform Work Order & Pelaporan Teknisi Berbasis Web PWA dan AI Vision (PT. Sharp Electronics Indonesia)",
        ha="center",
        va="center",
        fontsize=9.1,
        color="#94A3B8",
        zorder=3,
    )

    # System boundary
    B_LEFT, B_WIDTH, B_TOP, B_BOTTOM = 38.0, 99.0, 121.0, 18.0
    B_HEIGHT = B_TOP - B_BOTTOM
    ax.add_patch(
        FancyBboxPatch(
            (B_LEFT, B_BOTTOM),
            B_WIDTH,
            B_HEIGHT,
            boxstyle="round,pad=0.3,rounding_size=1.0",
            facecolor="#FFFFFF",
            edgecolor="#2563EB",
            linewidth=1.8,
            linestyle="--",
            zorder=1,
        )
    )
    ax.add_patch(
        FancyBboxPatch(
            (B_LEFT + 18.0, B_TOP - 4.5),
            B_WIDTH - 36.0,
            4.0,
            boxstyle="round,pad=0.2,rounding_size=0.5",
            facecolor="#EFF6FF",
            edgecolor="#BFDBFE",
            linewidth=1.0,
            zorder=2,
        )
    )
    ax.text(
        B_LEFT + B_WIDTH / 2,
        B_TOP - 2.5,
        "«system» Aquos Platinum (Web App PWA & AI Vision)",
        ha="center",
        va="center",
        fontsize=10.0,
        fontweight="bold",
        color="#1E40AF",
        zorder=3,
    )

    def draw_actor(x, y, name, subtitle, color):
        ax.add_patch(Circle((x, y + 14.0), 2.5, facecolor="#FFFFFF", edgecolor=color, linewidth=2.2, zorder=10))
        ax.plot([x, x], [y + 11.5, y + 3.0], color=color, linewidth=2.4, zorder=10)
        ax.plot([x - 4.5, x + 4.5], [y + 8.5, y + 8.5], color=color, linewidth=2.4, zorder=10)
        ax.plot([x, x - 3.8], [y + 3.0, y - 5.5], color=color, linewidth=2.4, zorder=10)
        ax.plot([x, x + 3.8], [y + 3.0, y - 5.5], color=color, linewidth=2.4, zorder=10)

        card_w, card_h = 28.0, 6.2
        card_x, card_y = x - card_w / 2, y - 13.5
        ax.add_patch(
            FancyBboxPatch(
                (card_x, card_y),
                card_w,
                card_h,
                boxstyle="round,pad=0.2,rounding_size=0.6",
                facecolor="#FFFFFF",
                edgecolor=color,
                linewidth=1.4,
                zorder=10,
            )
        )
        strip_h = 2.4
        ax.add_patch(
            FancyBboxPatch(
                (card_x, card_y + card_h - strip_h),
                card_w,
                strip_h,
                boxstyle="round,pad=0.1,rounding_size=0.4",
                facecolor=color,
                edgecolor="none",
                zorder=11,
            )
        )
        ax.text(x, card_y + card_h - strip_h / 2, name, ha="center", va="center", fontsize=8.8, fontweight="bold", color="#FFFFFF", zorder=12)
        ax.text(x, card_y + 1.8, subtitle, ha="center", va="center", fontsize=7.2, color="#64748B", zorder=12)

    COLOR_ADMIN = "#047857"
    COLOR_TECH = "#C2410C"
    draw_actor(18.0, 68.0, "Admin", "Operasional + Kelola Pengguna", COLOR_ADMIN)
    draw_actor(157.0, 68.0, "Teknisi", "Operasional Pelaporan Teknis", COLOR_TECH)

    # Accurate Use Cases matching routes/web.php & user role confirmation
    use_cases = [
        {"id": "UC-01", "name": "Autentikasi Pengguna (Login & Logout)", "sub": "Email/kata sandi, Passkey, & 2FA", "y": 110.5, "admin": True, "tech": True},
        {"id": "UC-02", "name": "Mengelola Tiket & Pelaporan Teknis", "sub": "Buat/ubah tiket, jenis kerja, jam, & catatan teknis", "y": 99.5, "admin": True, "tech": True},
        {"id": "UC-03", "name": "Pindai Dokumen SPK (AI Vision / OCR)", "sub": "Ekstraksi Groq/Gemini & fallback Tesseract OCR", "y": 88.5, "admin": True, "tech": True, "ext": True},
        {"id": "UC-04", "name": "Unggah Foto Kunjungan & Selesai", "sub": "Kompresi HTML5 Canvas & simpan ke Storage/S3", "y": 77.5, "admin": True, "tech": True},
        {"id": "UC-05", "name": "Melihat Detail Tiket & Navigasi Pelanggan", "sub": "Pintasan Telepon/WhatsApp & rute Google Maps", "y": 66.5, "admin": True, "tech": True},
        {"id": "UC-06", "name": "Memantau Dashboard, Filter & Status", "sub": "Filter Center/Deadline & toggle Belum Selesai/Selesai", "y": 55.5, "admin": True, "tech": True},
        {"id": "UC-07", "name": "Mengekspor Rekapitulasi Laporan (CSV)", "sub": "Unduh rekapitulasi tiket sesuai filter Dashboard", "y": 44.5, "admin": True, "tech": True},
        {"id": "UC-08", "name": "Mengelola Profil & Keamanan Akun", "sub": "Ubah nama, avatar, sandi, 2FA, & Passkey", "y": 33.5, "admin": True, "tech": True},
        {"id": "UC-09", "name": "Mengelola Akun Pengguna (Kelola User)", "sub": "Tambah, ubah, filter peran, & hapus akun (Admin Only)", "y": 22.5, "admin": True, "tech": False, "admin_only": True},
    ]

    UC_X = B_LEFT + B_WIDTH / 2
    uw, uh = 64.0, 6.8
    uc_coords = {}
    for uc in use_cases:
        uy = uc["y"]
        ax.add_patch(
            FancyBboxPatch(
                (UC_X - uw / 2 + 0.3, uy - uh / 2 - 0.3),
                uw,
                uh,
                boxstyle="round,pad=0.2,rounding_size=3.0",
                facecolor="#E2E8F0",
                edgecolor="none",
                zorder=3,
            )
        )
        bg = "#ECFDF5" if uc.get("admin_only") else "#F0F9FF"
        border = "#059669" if uc.get("admin_only") else "#0284C7"
        badge_bg = "#047857" if uc.get("admin_only") else "#0369A1"
        title_col = "#064E3B" if uc.get("admin_only") else "#0C4A6E"
        ax.add_patch(
            FancyBboxPatch(
                (UC_X - uw / 2, uy - uh / 2),
                uw,
                uh,
                boxstyle="round,pad=0.2,rounding_size=3.0",
                facecolor=bg,
                edgecolor=border,
                linewidth=1.4,
                zorder=4,
            )
        )
        bw, bh = 7.4, 2.3
        ax.add_patch(
            FancyBboxPatch(
                (UC_X - uw / 2 + 2.4, uy - bh / 2),
                bw,
                bh,
                boxstyle="round,pad=0.1,rounding_size=0.4",
                facecolor=badge_bg,
                edgecolor="none",
                zorder=5,
            )
        )
        ax.text(UC_X - uw / 2 + 2.4 + bw / 2, uy, uc["id"], ha="center", va="center", fontsize=7.2, fontweight="bold", color="#FFFFFF", zorder=6)
        ax.text(UC_X + 2.5, uy + 0.9, uc["name"], ha="center", va="center", fontsize=8.6, fontweight="bold", color=title_col, zorder=5)
        ax.text(UC_X + 2.5, uy - 1.2, uc["sub"], ha="center", va="center", fontsize=7.0, color="#64748B", zorder=5)
        uc_coords[uc["id"]] = {"x_left": UC_X - uw / 2, "x_right": UC_X + uw / 2, "y": uy}

    ADMIN_PT = (18.0 + 4.5, 68.0 + 8.5)
    TECH_PT = (157.0 - 4.5, 68.0 + 8.5)
    for uc in use_cases:
        if uc["admin"]:
            ax.plot([ADMIN_PT[0], uc_coords[uc["id"]]["x_left"]], [ADMIN_PT[1], uc_coords[uc["id"]]["y"]], color="#059669", linewidth=1.2, zorder=2)
        if uc["tech"]:
            ax.plot([TECH_PT[0], uc_coords[uc["id"]]["x_right"]], [TECH_PT[1], uc_coords[uc["id"]]["y"]], color="#EA580C", linewidth=1.2, zorder=2)

    # <<extend>> UC-03 -> UC-02
    p_uc3_top = (UC_X, uc_coords["UC-03"]["y"] + uh / 2)
    p_uc2_bot = (UC_X, uc_coords["UC-02"]["y"] - uh / 2)
    ax.add_patch(FancyArrowPatch(p_uc3_top, p_uc2_bot, arrowstyle="-|>", mutation_scale=11, color="#2563EB", linewidth=1.2, linestyle="--", zorder=8))
    ax.add_patch(FancyBboxPatch((UC_X + 2.5, (p_uc3_top[1] + p_uc2_bot[1]) / 2 - 0.9), 12.0, 1.8, boxstyle="round,pad=0.1,rounding_size=0.3", facecolor="#EFF6FF", edgecolor="#3B82F6", linewidth=0.8, zorder=9))
    ax.text(UC_X + 8.5, (p_uc3_top[1] + p_uc2_bot[1]) / 2, "«extend»", ha="center", va="center", fontsize=6.8, fontweight="bold", color="#1D4ED8", zorder=10)

    # Bottom Legend
    ax.add_patch(FancyBboxPatch((5.0, 2.0), 165.0, 14.0, boxstyle="round,pad=0.3,rounding_size=0.8", facecolor="#FFFFFF", edgecolor="#CBD5E1", linewidth=1.2, zorder=2))
    ax.text(87.5, 13.5, "MATRIKS HAK AKSES PERAN (RBAC) & KETERANGAN RELASI AQUOS PLATINUM", ha="center", va="center", fontsize=9.2, fontweight="bold", color="#0F172A", zorder=3)
    ax.text(8.0, 10.8, "[*] Garis Hijau : Asosiasi Peran Admin", ha="left", va="center", fontsize=7.6, fontweight="bold", color=COLOR_ADMIN, zorder=3)
    ax.text(52.0, 10.8, "[*] Garis Oranye : Asosiasi Peran Teknisi", ha="left", va="center", fontsize=7.6, fontweight="bold", color=COLOR_TECH, zorder=3)
    ax.text(98.0, 10.8, "[- - >] Panah Putus : Relasi «extend»", ha="left", va="center", fontsize=7.6, fontweight="bold", color="#1D4ED8", zorder=3)
    ax.text(136.0, 10.8, "[Kotak Hijau] : Khusus Admin", ha="left", va="center", fontsize=7.6, fontweight="bold", color=COLOR_ADMIN, zorder=3)
    ax.plot([8.0, 167.0], [9.5, 9.5], color="#E2E8F0", linewidth=1.0, zorder=3)
    rbac_notes = (
        "• Admin & Teknisi : Keduanya memiliki hak akses yang sama pada seluruh alur pelaporan teknis (UC-01 s.d. UC-08): kelola tiket, pindai SPK AI/OCR, foto bukti, & ekspor CSV.\n"
        "• Perbedaan Peran : Hanya peran Admin yang memiliki akses khusus ke menu Kelola Pengguna (UC-09) untuk menambah, mengubah, dan menghapus akun staf/teknisi.\n"
        "• Relasi «extend» : Fitur pindai SPK (UC-03) memperluas pengisian formulir tiket (UC-02) secara opsional untuk mengisi kolom data secara otomatis."
    )
    ax.text(8.0, 5.8, rbac_notes, ha="left", va="center", fontsize=7.3, color="#334155", linespacing=1.28, zorder=3)

    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
    plt.savefig("use_case_diagram_aquos.png", dpi=300, facecolor=fig.patch.get_facecolor(), bbox_inches="tight")
    plt.close(fig)


def generate_sequences():
    FONT_FAMILY = "DejaVu Sans"
    HEADER_BG = "#0F2A4A"
    BANNER_SUBTITLE = "#94A3B8"
    COLOR_ACTOR = "#16A34A"
    COLOR_BOUNDARY = "#0284C7"
    COLOR_CONTROLLER = "#6366F1"
    COLOR_SERVICE = "#EC4899"
    COLOR_ENTITY = "#F59E0B"
    COLOR_DB = "#475569"
    COLOR_ACTIVATION = "#E0F2FE"
    COLOR_ARROW = "#1E293B"
    COLOR_RETURN = "#64748B"

    def draw_header(ax, title, subtitle):
        ax.add_patch(patches.FancyBboxPatch((-2, 91), 108, 9, boxstyle="square,pad=0", facecolor=HEADER_BG, edgecolor="none", zorder=1))
        ax.add_patch(patches.Rectangle((-2, 90.5), 108, 0.5, facecolor="#38BDF8", edgecolor="none", zorder=2))
        ax.text(52, 95.5, title, ha="center", va="center", color="#FFFFFF", fontsize=11.5, fontweight="bold", family=FONT_FAMILY, zorder=3)
        ax.text(52, 92.5, subtitle, ha="center", va="center", color=BANNER_SUBTITLE, fontsize=8, family=FONT_FAMILY, zorder=3)

    def draw_lifeline(ax, x, top_y, bot_y, label, stereotype, color):
        box_w, box_h = 12.6, 5.2
        ax.add_patch(patches.FancyBboxPatch((x - box_w / 2, top_y - box_h / 2), box_w, box_h, boxstyle="round,pad=0.2,rounding_size=0.8", facecolor="#FFFFFF", edgecolor=color, linewidth=2, zorder=10))
        ax.text(x, top_y + 0.9, stereotype, ha="center", va="center", color=color, fontsize=6.6, fontweight="bold", family=FONT_FAMILY, zorder=11)
        ax.text(x, top_y - 1.1, label, ha="center", va="center", color="#0F172A", fontsize=7.0, fontweight="bold", family=FONT_FAMILY, zorder=11)
        ax.plot([x, x], [top_y - box_h / 2, bot_y], color="#94A3B8", linestyle="--", linewidth=1.2, zorder=2)

    def draw_actor(ax, x, top_y, bot_y, label):
        ax.add_patch(patches.Circle((x, top_y + 1.2), 1.0, facecolor="#DCFCE7", edgecolor=COLOR_ACTOR, linewidth=2, zorder=10))
        ax.plot([x, x], [top_y + 0.2, top_y - 1.2], color=COLOR_ACTOR, linewidth=2, zorder=10)
        ax.plot([x - 1.2, x + 1.2], [top_y - 0.3, top_y - 0.3], color=COLOR_ACTOR, linewidth=2, zorder=10)
        ax.plot([x, x - 1.0], [top_y - 1.2, top_y - 2.4], color=COLOR_ACTOR, linewidth=2, zorder=10)
        ax.plot([x, x + 1.0], [top_y - 1.2, top_y - 2.4], color=COLOR_ACTOR, linewidth=2, zorder=10)
        ax.text(x, top_y - 3.6, label, ha="center", va="center", color="#0F172A", fontsize=7.6, fontweight="bold", family=FONT_FAMILY, zorder=11)
        ax.plot([x, x], [top_y - 4.8, bot_y], color="#94A3B8", linestyle="--", linewidth=1.2, zorder=2)

    def draw_activation(ax, x, y_start, y_end):
        w = 1.6
        ax.add_patch(patches.Rectangle((x - w / 2, y_end), w, y_start - y_end, facecolor=COLOR_ACTIVATION, edgecolor="#0284C7", linewidth=1.2, zorder=5))

    def draw_message(ax, x1, x2, y, text, is_return=False):
        offset = 0.8
        if not is_return:
            ax.annotate("", xy=(x2, y), xytext=(x1, y), arrowprops=dict(arrowstyle="-|>", color=COLOR_ARROW, lw=1.3, mutation_scale=10), zorder=6)
            ax.text((x1 + x2) / 2, y + offset, text, ha="center", va="bottom", color=COLOR_ARROW, fontsize=6.9, fontweight="bold", family=FONT_FAMILY, zorder=7)
        else:
            ax.annotate("", xy=(x2, y), xytext=(x1, y), arrowprops=dict(arrowstyle="->", color=COLOR_RETURN, lw=1.2, linestyle="--", mutation_scale=10), zorder=6)
            ax.text((x1 + x2) / 2, y + offset, text, ha="center", va="bottom", color=COLOR_RETURN, fontsize=6.7, family=FONT_FAMILY, style="italic", zorder=7)

    def draw_self_call(ax, x, y_start, y_end, text):
        dx = 2.8
        ax.plot([x + 0.8, x + 0.8 + dx, x + 0.8 + dx, x + 0.8], [y_start, y_start, y_end, y_end], color=COLOR_ARROW, lw=1.2, zorder=6)
        ax.annotate("", xy=(x + 0.8, y_end), xytext=(x + 0.8 + 1.0, y_end), arrowprops=dict(arrowstyle="-|>", color=COLOR_ARROW, lw=1.2, mutation_scale=10), zorder=6)
        ax.text(x + 0.8 + dx + 0.5, (y_start + y_end) / 2, text, ha="left", va="center", color=COLOR_ARROW, fontsize=6.7, fontweight="bold", family=FONT_FAMILY, zorder=7)

    # 1. Login
    fig, ax = plt.subplots(figsize=(11.5, 8.5), dpi=300)
    ax.set_xlim(-2, 106); ax.set_ylim(0, 100); ax.axis("off")
    draw_header(ax, "SEQUENCE DIAGRAM: AUTENTIKASI PENGGUNA (LOGIN - UC-01)", "Sistem Pelaporan Teknis Aquos Platinum - PT. Sharp Electronics Indonesia")
    bot_y = 6
    x_act, x_bnd, x_ctl, x_ent, x_db = 9, 29, 51, 73, 94
    draw_actor(ax, x_act, 84, bot_y, "Pengguna\n(Admin/Teknisi)")
    draw_lifeline(ax, x_bnd, 84, bot_y, ":LoginPage", "<<boundary>>", COLOR_BOUNDARY)
    draw_lifeline(ax, x_ctl, 84, bot_y, ":AuthController", "<<controller>>", COLOR_CONTROLLER)
    draw_lifeline(ax, x_ent, 84, bot_y, ":User", "<<entity>>", COLOR_ENTITY)
    draw_lifeline(ax, x_db, 84, bot_y, ":PostgreSQL", "<<database>>", COLOR_DB)
    draw_activation(ax, x_bnd, 77, 10)
    draw_activation(ax, x_ctl, 68, 14)
    draw_activation(ax, x_ent, 65, 54)
    draw_activation(ax, x_db, 62, 57)
    draw_message(ax, x_act, x_bnd, 76, "1: Akses URL /login")
    draw_self_call(ax, x_bnd, 74, 71, "2: Render form login (Email/Password atau Passkey)")
    draw_message(ax, x_act, x_bnd, 69, "3: Submit kredensial login")
    draw_message(ax, x_bnd, x_ctl, 67, "4: POST /login")
    draw_message(ax, x_ctl, x_ent, 64, "5: where('email', $email)->first()")
    draw_message(ax, x_ent, x_db, 61, "6: SELECT * FROM users WHERE email=?")
    draw_message(ax, x_db, x_ent, 58, "7: Return user row", is_return=True)
    draw_message(ax, x_ent, x_ctl, 55, "8: Return User instance", is_return=True)
    draw_self_call(ax, x_ctl, 53, 50, "9: Hash::check(password, hash)")
    alt_top, alt_bot = 48, 10
    ax.add_patch(patches.FancyBboxPatch((20, alt_bot), 78, alt_top - alt_bot, boxstyle="round,pad=0.2,rounding_size=0.6", facecolor="#F8FAFC", edgecolor="#94A3B8", linewidth=1.2, zorder=3))
    ax.add_patch(patches.FancyBboxPatch((20, alt_top - 3.5), 9, 3.5, boxstyle="square,pad=0", facecolor="#E2E8F0", edgecolor="#94A3B8", linewidth=1.2, zorder=4))
    ax.text(24.5, alt_top - 1.8, "alt", ha="center", va="center", fontsize=8, fontweight="bold", color="#334155")
    ax.text(31, alt_top - 2.0, "[Kredensial Valid & Cocok]", fontsize=7.2, fontweight="bold", color="#16A34A")
    draw_activation(ax, x_db, 43, 37)
    draw_message(ax, x_ctl, x_db, 42, "10: regenerateSession() & simpan sesi")
    draw_message(ax, x_db, x_ctl, 38, "11: Session created", is_return=True)
    draw_message(ax, x_ctl, x_bnd, 34, "12: Redirect response (/dashboard)", is_return=True)
    draw_message(ax, x_bnd, x_act, 31, "13: Tampilkan Dashboard Aquos Platinum", is_return=True)
    ax.plot([20, 98], [27, 27], color="#94A3B8", linestyle="--", linewidth=1.2, zorder=4)
    ax.text(31, 25.0, "[Kredensial Tidak Valid]", fontsize=7.2, fontweight="bold", color="#DC2626")
    draw_message(ax, x_ctl, x_bnd, 20, "14: ValidationException (422 Unprocessable)", is_return=True)
    draw_message(ax, x_bnd, x_act, 15, "15: Tampilkan pesan error validasi", is_return=True)
    plt.tight_layout()
    plt.savefig("sequence_diagram_login_aquos.png", dpi=300, facecolor="#FFFFFF")
    plt.close()

    # 2. Pembuatan Tiket & Ekstraksi AI VLM + Fallback OCR
    fig, ax = plt.subplots(figsize=(13.5, 9.5), dpi=300)
    ax.set_xlim(-2, 106); ax.set_ylim(0, 100); ax.axis("off")
    draw_header(ax, "SEQUENCE DIAGRAM: SCAN SPK AI VLM & FALLBACK OCR (UC-02, UC-03)", "Sistem Pelaporan Teknis Aquos Platinum - PT. Sharp Electronics Indonesia")
    bot_y = 5
    x_act, x_bnd, x_sctl, x_srv, x_vlm, x_tctl, x_db = 6, 21, 36, 51, 66, 81, 96
    draw_actor(ax, x_act, 84, bot_y, "Pengguna\n(Admin/Teknisi)")
    draw_lifeline(ax, x_bnd, 84, bot_y, ":ScannerModal", "<<boundary>>", COLOR_BOUNDARY)
    draw_lifeline(ax, x_sctl, 84, bot_y, ":ScanDocController", "<<controller>>", COLOR_CONTROLLER)
    draw_lifeline(ax, x_srv, 84, bot_y, ":DocScannerService", "<<service>>", COLOR_SERVICE)
    draw_lifeline(ax, x_vlm, 84, bot_y, ":Groq/Gemini API", "<<external API>>", "#DC2626")
    draw_lifeline(ax, x_tctl, 84, bot_y, ":TicketController", "<<controller>>", COLOR_CONTROLLER)
    draw_lifeline(ax, x_db, 84, bot_y, ":PostgreSQL", "<<database>>", COLOR_DB)

    draw_activation(ax, x_bnd, 78, 9)
    draw_activation(ax, x_sctl, 71, 52)
    draw_activation(ax, x_srv, 68, 55)
    draw_activation(ax, x_vlm, 65, 58)
    draw_activation(ax, x_tctl, 29, 13)
    draw_activation(ax, x_db, 25, 16)

    draw_message(ax, x_act, x_bnd, 77, "1: Pilih / foto lembar SPK Sharp")
    draw_self_call(ax, x_bnd, 75, 72, "2: compressImage() di browser")

    # alt Online AI vs Fallback Tesseract
    alt_top, alt_bot = 71, 38
    ax.add_patch(patches.FancyBboxPatch((15, alt_bot), 63, alt_top - alt_bot, boxstyle="round,pad=0.2,rounding_size=0.6", facecolor="#F8FAFC", edgecolor="#94A3B8", linewidth=1.1, zorder=3))
    ax.add_patch(patches.FancyBboxPatch((15, alt_top - 3.2), 7.5, 3.2, boxstyle="square,pad=0", facecolor="#E2E8F0", edgecolor="#94A3B8", linewidth=1.1, zorder=4))
    ax.text(18.7, alt_top - 1.6, "alt", ha="center", va="center", fontsize=7.5, fontweight="bold", color="#334155")
    ax.text(24, alt_top - 1.8, "[Online: Ekstraksi AI Vision]", fontsize=6.9, fontweight="bold", color="#16A34A")

    draw_message(ax, x_bnd, x_sctl, 67, "3: POST /tickets/scan-document (file)")
    draw_message(ax, x_sctl, x_srv, 64, "4: scan($document)")
    draw_message(ax, x_srv, x_vlm, 61, "5: POST base64Image + prompt JSON")
    draw_message(ax, x_vlm, x_srv, 57, "6: Return structured JSON", is_return=True)
    draw_message(ax, x_srv, x_sctl, 54, "7: ParsedDocumentData DTO", is_return=True)
    draw_message(ax, x_sctl, x_bnd, 51, "8: JsonResponse {success: true, data}", is_return=True)

    ax.plot([15, 78], [47.5, 47.5], color="#94A3B8", linestyle="--", linewidth=1.1, zorder=4)
    ax.text(24, 45.6, "[Offline / AI Gagal: Fallback OCR Lokal]", fontsize=6.9, fontweight="bold", color="#D97706")
    draw_self_call(ax, x_bnd, 44, 40, "9: Tesseract.js OCR + parseRepairDocument()")

    draw_self_call(ax, x_bnd, 36, 33, "10: Review & Auto-Fill ke TicketForm")
    draw_message(ax, x_act, x_bnd, 32, "11: Koreksi/lengkapi data & klik Simpan")
    draw_message(ax, x_bnd, x_tctl, 28, "12: POST /tickets (form data)")
    draw_self_call(ax, x_tctl, 26, 23, "13: Set created_by")
    draw_message(ax, x_tctl, x_db, 21, "14: INSERT INTO service_tickets")
    draw_message(ax, x_db, x_tctl, 17, "15: Return ServiceTicket row", is_return=True)
    draw_message(ax, x_tctl, x_bnd, 14, "16: Redirect /dashboard + flash", is_return=True)
    draw_message(ax, x_bnd, x_act, 10, "17: Tampilkan toast 'Tiket Berhasil Ditambahkan'", is_return=True)
    plt.tight_layout()
    plt.savefig("sequence_diagram_ticket_vlm_aquos.png", dpi=300, facecolor="#FFFFFF")
    plt.close()

    # 3. Pelaporan & Penyelesaian Teknis (UC-02, UC-04, UC-06)
    fig, ax = plt.subplots(figsize=(12.5, 9), dpi=300)
    ax.set_xlim(-2, 106); ax.set_ylim(0, 100); ax.axis("off")
    draw_header(ax, "SEQUENCE DIAGRAM: PELAPORAN & PENYELESAIAN TEKNIS (UC-02, UC-04, UC-06)", "Sistem Pelaporan Teknis Aquos Platinum - PT. Sharp Electronics Indonesia")
    bot_y = 6
    x_act, x_bnd, x_cmp, x_ctl, x_sto, x_db = 7, 24, 41, 59, 77, 94
    draw_actor(ax, x_act, 84, bot_y, "Pengguna\n(Admin/Teknisi)")
    draw_lifeline(ax, x_bnd, 84, bot_y, ":TicketForm", "<<boundary>>", COLOR_BOUNDARY)
    draw_lifeline(ax, x_cmp, 84, bot_y, ":ImageCompressor", "<<utility>>", COLOR_SERVICE)
    draw_lifeline(ax, x_ctl, 84, bot_y, ":TicketController", "<<controller>>", COLOR_CONTROLLER)
    draw_lifeline(ax, x_sto, 84, bot_y, ":StorageDisk(S3)", "<<storage>>", "#0D9488")
    draw_lifeline(ax, x_db, 84, bot_y, ":PostgreSQL", "<<database>>", COLOR_DB)

    draw_activation(ax, x_bnd, 77, 10)
    draw_activation(ax, x_cmp, 68, 56)
    draw_activation(ax, x_ctl, 48, 15)
    draw_activation(ax, x_sto, 44, 34)
    draw_activation(ax, x_db, 30, 20)

    draw_message(ax, x_act, x_bnd, 76, "1: Buka form Edit Tiket (/tickets/{id}/edit)")
    draw_message(ax, x_act, x_bnd, 72, "2: Isi jam, work_types, & catatan teknis")
    draw_message(ax, x_act, x_bnd, 68, "3: Ambil Foto Kunjungan & Foto Selesai")
    draw_message(ax, x_bnd, x_cmp, 66, "4: compressImage(file, max=1600, q=0.82)")
    draw_self_call(ax, x_cmp, 64, 60, "5: HTML5 Canvas resize & JPEG compression")
    draw_message(ax, x_cmp, x_bnd, 57, "6: Return File terkompresi (< 500 KB)", is_return=True)
    draw_message(ax, x_act, x_bnd, 51, "7: Ubah work_status='selesai' & klik Simpan")
    draw_message(ax, x_bnd, x_ctl, 47, "8: POST /tickets/{id}?_method=PUT (multipart)")
    draw_message(ax, x_ctl, x_sto, 43, "9: storePublicly('tickets/visit & completion')")
    draw_self_call(ax, x_sto, 40, 37, "10: Simpan berkas foto di Storage/S3")
    draw_message(ax, x_sto, x_ctl, 35, "11: Return URL foto publik", is_return=True)
    draw_message(ax, x_ctl, x_db, 29, "12: UPDATE service_tickets SET work_status='selesai' ...")
    draw_message(ax, x_db, x_ctl, 23, "13: Affected rows success", is_return=True)
    draw_message(ax, x_ctl, x_bnd, 17, "14: Redirect /dashboard + flash", is_return=True)
    draw_message(ax, x_bnd, x_act, 12, "15: Tampilkan pesan 'Tiket berhasil diperbarui'", is_return=True)
    plt.tight_layout()
    plt.savefig("sequence_diagram_report_aquos.png", dpi=300, facecolor="#FFFFFF")
    plt.close()


def generate_flowcharts():
    plt.rcParams["font.sans-serif"] = "Arial"
    plt.rcParams["font.family"] = "sans-serif"

    def draw_terminal(ax, x, y, w, h, text, color="#0F2A4A", text_color="white", fontsize=9):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.05,rounding_size=0.35", facecolor=color, edgecolor="#0F172A", linewidth=1.5, zorder=3))
        ax.text(x, y, text, ha="center", va="center", color=text_color, fontsize=fontsize, fontweight="bold", zorder=4)

    def draw_process(ax, x, y, w, h, text, bg="#EFF6FF", border="#0284C7", text_color="#0F172A", fontsize=8.5, bold=False):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.08", facecolor=bg, edgecolor=border, linewidth=1.5, zorder=3))
        ax.text(x, y, text, ha="center", va="center", color=text_color, fontsize=fontsize, fontweight="bold" if bold else "normal", linespacing=1.2, zorder=4)

    def draw_decision(ax, x, y, w, h, text, bg="#FEF3C7", border="#D97706", text_color="#78350F", fontsize=8):
        pts = [[x, y + h / 2], [x + w / 2, y], [x, y - h / 2], [x - w / 2, y]]
        ax.add_patch(patches.Polygon(pts, closed=True, facecolor=bg, edgecolor=border, linewidth=1.6, zorder=3))
        ax.text(x, y, text, ha="center", va="center", color=text_color, fontsize=fontsize, fontweight="bold", linespacing=1.1, zorder=4)

    def draw_io(ax, x, y, w, h, text, bg="#F3E8FF", border="#7C3AED", text_color="#4C1D95", fontsize=8.5):
        slant = w * 0.12
        pts = [[x - w / 2 + slant, y + h / 2], [x + w / 2, y + h / 2], [x + w / 2 - slant, y - h / 2], [x - w / 2, y - h / 2]]
        ax.add_patch(patches.Polygon(pts, closed=True, facecolor=bg, edgecolor=border, linewidth=1.5, zorder=3))
        ax.text(x, y, text, ha="center", va="center", color=text_color, fontsize=fontsize, linespacing=1.2, zorder=4)

    def draw_arrow(ax, start, end, label=None, label_pos=None, color="#334155", lw=1.5):
        ax.annotate("", xy=end, xytext=start, arrowprops=dict(arrowstyle="-|>", color=color, linewidth=lw, mutation_scale=12, shrinkA=3, shrinkB=3), zorder=2)
        if label and label_pos:
            lc = "#B45309" if label in ["Ya", "Admin"] else "#DC2626" if label in ["Tidak", "Tidak (Batal)"] else "#2563EB"
            ax.text(label_pos[0], label_pos[1], label, ha="center", va="center", fontsize=7.4, fontweight="bold", color=lc, bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="#E2E8F0", linewidth=0.8), zorder=5)

    # 1. Flowchart Sistem Utama Aquos Platinum (Gambar 3.9)
    fig, ax = plt.subplots(figsize=(11, 16), dpi=300)
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off"); fig.patch.set_facecolor("white")
    ax.text(50, 98.0, "FLOWCHART SISTEM UTAMA AQUOS PLATINUM", ha="center", va="center", fontsize=13, fontweight="bold", color="#0F2A4A")
    ax.text(50, 96.3, "Alur Terpadu Pelaporan Teknis (Admin & Teknisi) serta Hak Khusus Admin (Kelola Pengguna)", ha="center", va="center", fontsize=9.0, color="#64748B")

    draw_terminal(ax, 50, 93.0, 20, 3.0, "MULAI")
    draw_io(ax, 50, 87.2, 42, 4.0, "Akses /login & Input Kredensial\n(Email & Kata Sandi atau Passkey)", bg="#F1F5F9", border="#64748B", text_color="#1E293B", fontsize=8.3)
    draw_arrow(ax, (50, 91.5), (50, 89.2))
    draw_process(ax, 50, 81.2, 38, 3.6, "Verifikasi Kredensial\n(Laravel Fortify & Hash::check)", bg="#EFF6FF", border="#0284C7", text_color="#1E3A8A", fontsize=8.2)
    draw_arrow(ax, (50, 85.2), (50, 83.0))
    draw_decision(ax, 50, 74.0, 26, 5.8, "Kredensial\nValid?")
    draw_arrow(ax, (50, 79.4), (50, 76.9))
    ax.plot([37, 20, 20, 30], [74.0, 74.0, 87.2, 87.2], color="#DC2626", lw=1.3, zorder=2)
    draw_arrow(ax, (20, 87.2), (30, 87.2), label="Tidak (Error)", label_pos=(20, 80.5))

    draw_process(ax, 50, 65.5, 44, 4.2, "Tampilkan Dashboard Aquos Platinum (/dashboard)\nStatistik Tiket, Daftar Work Order & Navigasi", bg="#E0F2FE", border="#0284C7", text_color="#0369A1", fontsize=8.3, bold=True)
    draw_arrow(ax, (50, 71.1), (50, 67.6), label="Ya", label_pos=(53.0, 69.3))

    draw_decision(ax, 50, 56.5, 30, 6.2, "Pilih Menu /\nAksi Pengguna?")
    draw_arrow(ax, (50, 63.4), (50, 59.6))

    # 4 Operations on Left/Center + Kelola User (Role=Admin?) on Right
    draw_process(ax, 15, 44.0, 24, 5.0, "Tambah / Scan Tiket\n(AI Vision Groq/Gemini\n+ Fallback Tesseract OCR)", bg="#F0FDF4", border="#16A34A", text_color="#14532D", fontsize=7.6)
    draw_process(ax, 42, 44.0, 24, 5.0, "Lengkapi Pelaporan &\nFoto (HTML5 Canvas),\nToggle Selesai / Detail", bg="#EFF6FF", border="#0284C7", text_color="#1E3A8A", fontsize=7.6)
    draw_process(ax, 15, 34.5, 24, 4.4, "Filter, Cari Tiket &\nEkspor Laporan (CSV)\nserta Kelola Profil", bg="#EFF6FF", border="#0284C7", text_color="#1E3A8A", fontsize=7.6)

    # Admin branch on right
    draw_decision(ax, 76, 49.0, 22, 5.8, "Role =\nAdmin?", bg="#F5F3FF", border="#7C3AED", text_color="#4C1D95", fontsize=8.0)
    draw_arrow(ax, (65, 56.5), (76, 51.9), label="Kelola User", label_pos=(74.5, 56.5))
    draw_process(ax, 76, 38.0, 24, 4.6, "Kelola Pengguna (/users)\nTambah, Ubah & Hapus\nAkun (Admin Only)", bg="#F5F3FF", border="#7C3AED", text_color="#4C1D95", fontsize=7.7, bold=True)
    draw_arrow(ax, (76, 46.1), (76, 40.3), label="Ya", label_pos=(79.0, 43.2))
    ax.plot([87, 94, 94, 72], [49.0, 49.0, 65.5, 65.5], color="#DC2626", lw=1.2, ls="--", zorder=2)
    draw_arrow(ax, (94, 65.5), (72, 65.5), label="Tidak (403)", label_pos=(94, 57.5))

    # Connect decision to ticket ops
    draw_arrow(ax, (38, 55.0), (15, 46.5))
    draw_arrow(ax, (46, 53.5), (42, 46.5))
    ax.plot([35, 29, 29, 27], [56.5, 56.5, 34.5, 34.5], color="#0284C7", lw=1.2, zorder=2)
    draw_arrow(ax, (29, 34.5), (27, 34.5))

    draw_process(ax, 50, 23.5, 48, 4.2, "Kueri Basis Data PostgreSQL (INSERT / UPDATE / SELECT)\n& Simpan Berkas Foto ke Storage / S3", bg="#F1F5F9", border="#475569", text_color="#0F172A", fontsize=8.0, bold=True)
    draw_arrow(ax, (15, 41.5), (34, 25.6))
    draw_arrow(ax, (42, 41.5), (46, 25.6))
    draw_arrow(ax, (15, 32.3), (38, 25.6))
    draw_arrow(ax, (76, 35.7), (64, 25.6))

    draw_decision(ax, 50, 12.5, 22, 5.2, "Pengguna\nLogout?")
    draw_arrow(ax, (50, 21.4), (50, 15.1))
    draw_terminal(ax, 50, 3.0, 20, 2.8, "SELESAI")
    draw_arrow(ax, (50, 9.9), (50, 4.4), label="Ya", label_pos=(53.0, 7.2))
    ax.plot([39, 5, 5, 28], [12.5, 12.5, 65.5, 65.5], color="#94A3B8", lw=1.2, ls="--", zorder=2)
    draw_arrow(ax, (5, 65.5), (28, 65.5), label="Tidak", label_pos=(5, 38.0))

    plt.tight_layout()
    plt.savefig("flowchart_sistem_utama_aquos.png", dpi=300, bbox_inches="tight")
    plt.close()

    # 2. Flowchart Pipeline Ekstraksi Dokumen AI VLM + Fallback OCR (Gambar 3.10)
    fig, ax = plt.subplots(figsize=(10.5, 15.5), dpi=300)
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off"); fig.patch.set_facecolor("white")
    ax.text(50, 98.2, "FLOWCHART PIPELINE SCAN SPK (AI VLM & FALLBACK OCR)", ha="center", va="center", fontsize=12.5, fontweight="bold", color="#0F2A4A")
    ax.text(50, 96.5, "Aquos Platinum: Ekstraksi Groq/Gemini VLM dengan Fallback Otomatis Tesseract.js", ha="center", va="center", fontsize=9.2, color="#64748B")

    draw_terminal(ax, 50, 93.2, 20, 3.0, "MULAI")
    draw_io(ax, 50, 87.2, 46, 4.2, "Pengguna Klik 'Scan Dokumen' &\nAmbil / Pilih Foto SPK Sharp", bg="#F3E8FF", border="#7C3AED", text_color="#4C1D95", fontsize=8.3)
    draw_arrow(ax, (50, 91.7), (50, 89.3))
    draw_decision(ax, 50, 80.0, 30, 5.4, "Format Citra &\nUkuran <= 10 MB?")
    draw_arrow(ax, (50, 85.1), (50, 82.7))
    ax.plot([35, 18, 18, 27], [80.0, 80.0, 87.2, 87.2], color="#DC2626", lw=1.2, zorder=2)
    draw_arrow(ax, (18, 87.2), (27, 87.2), label="Tidak", label_pos=(18, 83.6))

    draw_process(ax, 50, 72.8, 44, 3.6, "Kompresi Awal Citra di Browser (HTML5 Canvas)\n& Cek Status Koneksi (navigator.onLine)", bg="#EFF6FF", border="#0284C7", text_color="#1E3A8A", fontsize=8.0)
    draw_arrow(ax, (50, 77.3), (50, 74.6), label="Ya", label_pos=(52.8, 76.0))

    draw_decision(ax, 50, 64.5, 30, 5.8, "Online & API AI\nBerhasil?")
    draw_arrow(ax, (50, 71.0), (50, 67.4))

    # Left branch: AI Vision (Groq / Gemini)
    draw_process(ax, 25, 53.5, 38, 6.2, "POST /tickets/scan-document\nEncode Base64 + Structured Prompt\nInferensi Groq (Qwen 3.8) / Gemini VLM\n& Parsing JSON -> ParsedDocumentData", bg="#F0FDF4", border="#16A34A", text_color="#14532D", fontsize=7.6, bold=True)
    draw_arrow(ax, (35, 64.5), (25, 56.6), label="Ya (AI Vision)", label_pos=(26.5, 61.5))

    # Right branch: Fallback Tesseract.js
    draw_process(ax, 76, 53.5, 36, 6.2, "Fallback OCR Lokal (Browser)\nPreprocess Grayscale & Kontras\nTesseract.js Recognize (2-Pass)\n+ Regex Parser (parseRepairDocument)", bg="#FEF3C7", border="#D97706", text_color="#78350F", fontsize=7.6, bold=True)
    draw_arrow(ax, (65, 64.5), (76, 56.6), label="Tidak / Gagal", label_pos=(74.5, 61.5))

    draw_io(ax, 50, 40.5, 48, 4.4, "Tampilkan Layar Pratinjau (Review) &\nAuto-Fill Kolom Formulir TicketForm", bg="#F3E8FF", border="#7C3AED", text_color="#4C1D95", fontsize=8.2)
    draw_arrow(ax, (25, 50.4), (42, 42.7))
    draw_arrow(ax, (76, 50.4), (58, 42.7))

    draw_decision(ax, 50, 31.0, 30, 5.6, "Pengguna Koreksi\n& Klik Simpan?")
    draw_arrow(ax, (50, 38.3), (50, 33.8))
    ax.plot([35, 16, 16, 30], [31.0, 31.0, 12.0, 12.0], color="#64748B", lw=1.2, zorder=2)
    draw_arrow(ax, (16, 12.0), (30, 12.0), label="Batal", label_pos=(16, 21.5))

    draw_process(ax, 50, 21.5, 44, 4.0, "Eksekusi POST /tickets ke ServiceTicketController\n& Simpan Data ke Tabel service_tickets (PostgreSQL)", bg="#DCFCE7", border="#16A34A", text_color="#14532D", fontsize=8.0, bold=True)
    draw_arrow(ax, (50, 28.2), (50, 23.5), label="Ya", label_pos=(52.8, 25.8))

    draw_io(ax, 50, 12.0, 40, 3.8, "Tampilkan Toast Sukses &\nSegarkan Daftar Tiket Dashboard", bg="#F1F5F9", border="#64748B", text_color="#0F172A", fontsize=8.0)
    draw_arrow(ax, (50, 19.5), (50, 13.9))
    draw_terminal(ax, 50, 3.5, 20, 2.8, "SELESAI")
    draw_arrow(ax, (50, 10.1), (50, 4.9))
    plt.tight_layout()
    plt.savefig("flowchart_ekstraksi_vlm_aquos.png", dpi=300, bbox_inches="tight")
    plt.close()

    # 3. Flowchart Kompresi Citra Canvas (Gambar 3.11) - fix label overlap & Aquos Platinum title
    fig, ax = plt.subplots(figsize=(10.5, 16), dpi=300)
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off"); fig.patch.set_facecolor("white")
    ax.text(50, 98.2, "FLOWCHART KOMPRESI CITRA KLIEN HTML5 CANVAS", ha="center", va="center", fontsize=12.5, fontweight="bold", color="#0F2A4A")
    ax.text(50, 96.6, "Aquos Platinum: Client-Side Resampling & JPEG Compression (image-compressor.ts)", ha="center", va="center", fontsize=9.2, color="#64748B")

    draw_terminal(ax, 50, 93.5, 20, 3.0, "MULAI")
    draw_io(ax, 50, 87.2, 44, 4.2, "Pengguna Memilih / Memotret Foto via Web/PWA\n(Menerima Objek File Asli)", bg="#F3E8FF", border="#7C3AED", text_color="#4C1D95", fontsize=8.3)
    draw_arrow(ax, (50, 92.0), (50, 89.3))
    draw_decision(ax, 50, 79.5, 28, 5.8, "Tipe MIME Citra?\n(file.type image/*)")
    draw_arrow(ax, (50, 85.1), (50, 82.4))

    # Bypass if not image: route far right x=91 so ZERO overlap!
    ax.plot([64, 91, 91], [79.5, 79.5, 11.0], color="#94A3B8", lw=1.3, ls="--", zorder=2)
    draw_arrow(ax, (91, 11.0), (71, 11.0), label="Bukan Citra\n(Return File Asli)", label_pos=(91, 45.0))

    draw_process(ax, 50, 71.5, 42, 4.0, "Buat Object URL via URL.createObjectURL(file) &\nMuat Citra ke Objek new Image()", bg="#EFF6FF", border="#0284C7", text_color="#1E3A8A", fontsize=8.0)
    draw_arrow(ax, (50, 76.6), (50, 73.5), label="Ya", label_pos=(52.5, 75.0))
    draw_process(ax, 50, 64.0, 42, 4.2, "Event img.onload Terpicu:\nBaca Lebar (width) & Tinggi (height) Asli;\nRevoke URL via URL.revokeObjectURL()", bg="#EFF6FF", border="#0284C7", text_color="#1E3A8A", fontsize=8.0)
    draw_arrow(ax, (50, 69.5), (50, 66.1))
    draw_decision(ax, 50, 55.5, 30, 6.2, "Dimensi > Batas Maks?\n(width > 1600 ATAU\nheight > 1600)", fontsize=7.8)
    draw_arrow(ax, (50, 61.9), (50, 58.6))
    draw_decision(ax, 30, 45.0, 24, 6.0, "Rasio Aspek:\n(W/H > 1600/1600)?", fontsize=7.5)
    draw_arrow(ax, (35, 55.5), (30, 48.0), label="Ya (Perlu Scaling)", label_pos=(28.5, 52.0))
    draw_process(ax, 15, 36.5, 25, 4.4, "Koreksi Skala Landscape:\nheight = round((H * 1600) / W)\nwidth = 1600", bg="#F0FDF4", border="#16A34A", text_color="#14532D", fontsize=7.4)
    draw_arrow(ax, (18, 45.0), (15, 38.7), label="Ya", label_pos=(15.5, 43.0))
    draw_process(ax, 43, 36.5, 25, 4.4, "Koreksi Skala Portrait:\nwidth = round((W * 1600) / H)\nheight = 1600", bg="#F0FDF4", border="#16A34A", text_color="#14532D", fontsize=7.4)
    draw_arrow(ax, (42, 45.0), (43, 38.7), label="Tidak", label_pos=(43.5, 42.5))
    draw_process(ax, 70, 45.0, 23, 3.8, "Pertahankan Dimensi Asli:\nwidth = width, height = height", bg="#F1F5F9", border="#64748B", text_color="#334155", fontsize=7.4)
    draw_arrow(ax, (65, 55.5), (70, 46.9), label="Tidak (<=1600px)", label_pos=(70.0, 52.0))

    draw_process(ax, 50, 26.5, 46, 4.8, "Inisialisasi Off-Screen Canvas (width x height) &\nRender Ulang Citra via 2D Context:\nctx.drawImage(img, 0, 0, width, height)", bg="#EFF6FF", border="#0284C7", text_color="#1E3A8A", fontsize=8.0, bold=True)
    draw_arrow(ax, (15, 34.3), (35, 28.9))
    draw_arrow(ax, (43, 34.3), (46, 28.9))
    draw_arrow(ax, (70, 43.1), (62, 28.9))
    draw_process(ax, 50, 18.5, 46, 4.4, "Kompresi Format JPEG Kualitas 0.82:\ncanvas.toBlob(callback, 'image/jpeg', 0.82) ->\nReduksi Ukuran Berkas dari ~5 MB menjadi < 500 KB", bg="#DCFCE7", border="#16A34A", text_color="#14532D", fontsize=8.0, bold=True)
    draw_arrow(ax, (50, 24.1), (50, 20.7))
    draw_io(ax, 50, 11.0, 42, 4.0, "Instansiasi new File([blob], file.name) &\nKembalikan Berkas Terkompresi Siap Unggah", bg="#F3E8FF", border="#7C3AED", text_color="#4C1D95", fontsize=8.1)
    draw_arrow(ax, (50, 16.3), (50, 13.0))
    draw_terminal(ax, 50, 2.8, 20, 2.8, "SELESAI")
    draw_arrow(ax, (50, 9.0), (50, 4.2))
    plt.tight_layout()
    plt.savefig("flowchart_kompresi_canvas_aquos.png", dpi=300, bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    generate_use_case()
    generate_sequences()
    generate_flowcharts()
    print("Generated Use Case, 3 Sequences, and 3 Flowcharts for Aquos Platinum!")
