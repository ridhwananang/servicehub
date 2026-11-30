import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Polygon


def draw_flow_arrow(ax, p_start, p_end, waypoints=None, color="#334155"):
    pts = [p_start]
    if waypoints:
        pts.extend(waypoints)
    pts.append(p_end)

    for i in range(len(pts) - 1):
        p1 = pts[i]
        p2 = pts[i + 1]
        if i == len(pts) - 2:
            arrow = FancyArrowPatch(
                p1,
                p2,
                arrowstyle="-|>",
                mutation_scale=13,
                color=color,
                linewidth=1.45,
                zorder=8,
            )
            ax.add_patch(arrow)
        else:
            ax.plot(
                [p1[0], p2[0]],
                [p1[1], p2[1]],
                color=color,
                linewidth=1.45,
                zorder=7,
            )


def draw_action_card(
    ax,
    cx,
    cy,
    lines,
    step_num,
    tag=None,
    tag_theme="amber",
    width=24.0,
    height=5.6,
    fontsize=8.4,
):
    x = cx - width / 2
    y = cy - height / 2

    shadow = FancyBboxPatch(
        (x + 0.25, y - 0.25),
        width,
        height,
        boxstyle="round,pad=0.2,rounding_size=0.6",
        facecolor="#E2E8F0",
        edgecolor="none",
        zorder=4,
    )
    ax.add_patch(shadow)

    box = FancyBboxPatch(
        (x, y),
        width,
        height,
        boxstyle="round,pad=0.2,rounding_size=0.6",
        facecolor="#FFFFFF",
        edgecolor="#64748B",
        linewidth=1.2,
        zorder=5,
    )
    ax.add_patch(box)

    badge_w, badge_h = 3.8, 1.35
    badge = FancyBboxPatch(
        (x + 0.55, y + height - badge_h - 0.45),
        badge_w,
        badge_h,
        boxstyle="round,pad=0.1,rounding_size=0.3",
        facecolor="#0F172A",
        edgecolor="none",
        zorder=6,
    )
    ax.add_patch(badge)
    ax.text(
        x + 0.55 + badge_w / 2,
        y + height - 0.45 - badge_h / 2,
        f"No. {step_num}",
        ha="center",
        va="center",
        fontsize=6.8,
        fontweight="bold",
        color="#FFFFFF",
        zorder=7,
    )

    if tag:
        tag_colors = {
            "amber": {"bg": "#FEF3C7", "border": "#D97706", "text": "#92400E"},
            "blue": {"bg": "#DBEAFE", "border": "#2563EB", "text": "#1E40AF"},
            "green": {"bg": "#DCFCE7", "border": "#16A34A", "text": "#166534"},
            "purple": {"bg": "#F3E8FF", "border": "#9333EA", "text": "#6B21A8"},
            "red": {"bg": "#FEE2E2", "border": "#DC2626", "text": "#991B1B"},
        }
        tc = tag_colors.get(tag_theme, tag_colors["amber"])
        tag_w = max(5.5, len(tag) * 0.41 + 1.8)
        tag_box = FancyBboxPatch(
            (x + width - tag_w - 0.55, y + height - badge_h - 0.45),
            tag_w,
            badge_h,
            boxstyle="round,pad=0.1,rounding_size=0.3",
            facecolor=tc["bg"],
            edgecolor=tc["border"],
            linewidth=0.75,
            zorder=6,
        )
        ax.add_patch(tag_box)
        ax.text(
            x + width - tag_w / 2 - 0.55,
            y + height - 0.45 - badge_h / 2,
            tag,
            ha="center",
            va="center",
            fontsize=6.4,
            fontweight="bold",
            color=tc["text"],
            zorder=7,
        )

    text_content = "\n".join(lines)
    ax.text(
        cx,
        cy - 0.52,
        text_content,
        ha="center",
        va="center",
        fontsize=fontsize,
        fontweight="normal",
        color="#0F172A",
        multialignment="center",
        linespacing=1.22,
        zorder=6,
    )


def draw_diamond(ax, cx, cy, label_lines, w=11.0, h=5.0):
    pts = [
        (cx, cy + h / 2),
        (cx + w / 2, cy),
        (cx, cy - h / 2),
        (cx - w / 2, cy),
    ]
    shadow_pts = [(px + 0.25, py - 0.25) for px, py in pts]
    ax.add_patch(
        Polygon(shadow_pts, closed=True, facecolor="#E2E8F0", edgecolor="none", zorder=4)
    )
    ax.add_patch(
        Polygon(
            pts,
            closed=True,
            facecolor="#FEF9C3",
            edgecolor="#CA8A04",
            linewidth=1.3,
            zorder=5,
        )
    )
    ax.text(
        cx,
        cy,
        "\n".join(label_lines),
        ha="center",
        va="center",
        fontsize=8.0,
        fontweight="bold",
        color="#713F12",
        multialignment="center",
        linespacing=1.15,
        zorder=6,
    )


def generate_berjalan():
    plt.rcParams["font.family"] = "Segoe UI"
    fig, ax = plt.subplots(figsize=(13.5, 16.5), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    fig.patch.set_facecolor("#F8FAFC")

    title_box = FancyBboxPatch(
        (4.0, 92.2),
        92.0,
        6.2,
        boxstyle="round,pad=0.4,rounding_size=0.8",
        facecolor="#0F172A",
        edgecolor="#1E293B",
        linewidth=1.2,
        zorder=2,
    )
    ax.add_patch(title_box)
    ax.text(
        50.0,
        95.9,
        "ACTIVITY DIAGRAM - SISTEM BERJALAN (AS-IS / MANUAL)",
        ha="center",
        va="center",
        fontsize=15,
        fontweight="bold",
        color="#FFFFFF",
        zorder=3,
    )
    ax.text(
        50.0,
        93.6,
        "Alur Penanganan Servis Unit Elektronik Sharp Menggunakan SPK Kertas Rangkap Tiga (PT. Sharp Electronics Indonesia)",
        ha="center",
        va="center",
        fontsize=9.2,
        color="#CBD5E1",
        zorder=3,
    )

    L_LEFT, L_WIDTH, L_TOP, L_BOTTOM = 4.0, 92.0, 90.6, 8.8
    L_HEIGHT = L_TOP - L_BOTTOM
    ax.add_patch(
        FancyBboxPatch(
            (L_LEFT, L_BOTTOM),
            L_WIDTH,
            L_HEIGHT,
            boxstyle="round,pad=0.2,rounding_size=0.8",
            facecolor="#FFFFFF",
            edgecolor="#CBD5E1",
            linewidth=1.5,
            zorder=1,
        )
    )

    col_w = L_WIDTH / 3.0
    col_x0, col_x1, col_x2 = L_LEFT, L_LEFT + col_w, L_LEFT + 2 * col_w
    ax.plot([col_x1, col_x1], [L_BOTTOM, L_TOP], color="#E2E8F0", linewidth=1.2, zorder=2)
    ax.plot([col_x2, col_x2], [L_BOTTOM, L_TOP], color="#E2E8F0", linewidth=1.2, zorder=2)

    HEADER_H = 4.8
    headers = [
        {
            "x": col_x0,
            "title": "PELANGGAN (CUSTOMER)",
            "role": "Pemilik Unit Elektronik Sharp",
            "color": "#1E3A8A",
        },
        {
            "x": col_x1,
            "title": "ADMIN SERVICE CENTER",
            "role": "Penerima Order & Rekapitulasi",
            "color": "#065F46",
        },
        {
            "x": col_x2,
            "title": "TEKNISI LAPANGAN",
            "role": "Pelaksana Servis Kunjungan",
            "color": "#9A3412",
        },
    ]
    for h in headers:
        ax.add_patch(
            patches.Rectangle(
                (h["x"], L_TOP - HEADER_H),
                col_w,
                HEADER_H,
                facecolor=h["color"],
                edgecolor="none",
                zorder=3,
            )
        )
        ax.text(
            h["x"] + col_w / 2,
            L_TOP - 1.8,
            h["title"],
            ha="center",
            va="center",
            fontsize=10.8,
            fontweight="bold",
            color="#FFFFFF",
            zorder=4,
        )
        ax.text(
            h["x"] + col_w / 2,
            L_TOP - 3.4,
            f"[{h['role']}]",
            ha="center",
            va="center",
            fontsize=8.2,
            color="#E2E8F0",
            zorder=4,
        )

    C1 = col_x0 + col_w / 2
    C2 = col_x1 + col_w / 2
    C3 = col_x2 + col_w / 2
    ACT_W, ACT_H = 24.4, 5.7

    Y_START = 81.8
    ax.add_patch(
        Circle((C1, Y_START), 1.25, facecolor="#0F172A", edgecolor="#64748B", linewidth=1.5, zorder=8)
    )
    ax.text(C1, Y_START + 1.8, "START", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#475569", zorder=8)

    Y1 = 73.2
    draw_action_card(
        ax,
        C1,
        Y1,
        ["Menyampaikan keluhan kerusakan", "unit elektronik Sharp beserta kontak", "(via telepon atau datang langsung)"],
        1,
        tag="Lisan / Tatap Muka",
        tag_theme="blue",
        width=ACT_W,
        height=ACT_H,
    )

    Y2 = 73.2
    draw_action_card(
        ax,
        C2,
        Y2,
        ["Mencatat keluhan, data unit, cabang", "Mainwork Center, & jadwal target", "ke SPK kertas rangkap tiga"],
        2,
        tag="SPK Kertas x3",
        tag_theme="amber",
        width=ACT_W,
        height=ACT_H,
    )

    Y3 = 61.6
    draw_action_card(
        ax,
        C2,
        Y3,
        ["Meletakkan lembaran fisik SPK", "ke buku tugas atau baki penugasan", "harian teknisi lapangan"],
        3,
        tag="Baki Tugas Fisik",
        tag_theme="amber",
        width=ACT_W,
        height=ACT_H,
    )

    Y4 = 61.6
    draw_action_card(
        ax,
        C3,
        Y4,
        ["Mengambil berkas SPK fisik dari", "baki tugas dan menyusun rute", "kunjungan secara manual"],
        4,
        tag="Berkas Fisik SPK",
        tag_theme="amber",
        width=ACT_W,
        height=ACT_H,
    )

    Y5 = 50.0
    draw_action_card(
        ax,
        C3,
        Y5,
        ["Mendatangi alamat pelanggan,", "memeriksa kondisi unit Sharp,", "serta mendiagnosis kerusakan"],
        5,
        tag="Kunjungan Lapangan",
        tag_theme="amber",
        width=ACT_W,
        height=ACT_H,
    )

    Y6 = 38.4
    draw_action_card(
        ax,
        C3,
        Y6,
        ["Memperbaiki unit, mencatat tindakan", "& suku cadang di kertas SPK, lalu", "meminta tanda tangan pelanggan"],
        6,
        tag="TTD Basah Kertas",
        tag_theme="amber",
        width=ACT_W,
        height=ACT_H,
    )

    Y7 = 26.8
    draw_action_card(
        ax,
        C3,
        Y7,
        ["Membawa pulang lembar SPK fisik", "kembali ke kantor service center", "(sore hari / keesokan harinya)"],
        7,
        tag="Pengembalian Berkas",
        tag_theme="red",
        width=ACT_W,
        height=ACT_H,
    )

    Y8 = 26.8
    draw_action_card(
        ax,
        C2,
        Y8,
        ["Menerima SPK bertanda tangan", "dan mengetik ulang data pengerjaan", "ke spreadsheet Excel / buku rekap"],
        8,
        tag="Entri Ulang Excel",
        tag_theme="red",
        width=ACT_W,
        height=ACT_H,
    )

    Y_END = 14.8
    ax.add_patch(Circle((C2, Y_END), 1.6, facecolor="none", edgecolor="#0F172A", linewidth=1.8, zorder=8))
    ax.add_patch(Circle((C2, Y_END), 1.0, facecolor="#0F172A", edgecolor="none", zorder=9))
    ax.text(C2, Y_END - 2.2, "END (SELESAI)", ha="center", va="top", fontsize=7.8, fontweight="bold", color="#475569", zorder=8)

    draw_flow_arrow(ax, (C1, Y_START - 1.25), (C1, Y1 + ACT_H / 2))
    draw_flow_arrow(ax, (C1 + ACT_W / 2, Y1), (C2 - ACT_W / 2, Y2))
    draw_flow_arrow(ax, (C2, Y2 - ACT_H / 2), (C2, Y3 + ACT_H / 2))
    draw_flow_arrow(ax, (C2 + ACT_W / 2, Y3), (C3 - ACT_W / 2, Y4))
    draw_flow_arrow(ax, (C3, Y4 - ACT_H / 2), (C3, Y5 + ACT_H / 2))
    draw_flow_arrow(ax, (C3, Y5 - ACT_H / 2), (C3, Y6 + ACT_H / 2))
    draw_flow_arrow(ax, (C3, Y6 - ACT_H / 2), (C3, Y7 + ACT_H / 2))
    draw_flow_arrow(ax, (C3 - ACT_W / 2, Y7), (C2 + ACT_W / 2, Y8))
    draw_flow_arrow(ax, (C2, Y8 - ACT_H / 2), (C2, Y_END + 1.6))

    banner_y, banner_h = 1.2, 6.0
    ax.add_patch(
        FancyBboxPatch(
            (4.0, banner_y),
            92.0,
            banner_h,
            boxstyle="round,pad=0.3,rounding_size=0.6",
            facecolor="#FFFBEB",
            edgecolor="#F59E0B",
            linewidth=1.2,
            zorder=2,
        )
    )
    ax.text(
        6.0,
        banner_y + 4.4,
        "KELEMAHAN UTAMA SISTEM BERJALAN (AS-IS):",
        ha="left",
        va="center",
        fontsize=9.0,
        fontweight="bold",
        color="#B45309",
        zorder=3,
    )
    pain_points = (
        "• Kerentanan Arsip Fisik   : Kertas SPK rangkap tiga rentan sobek, basah, hilang di jalan, atau tulisannya sulit terbaca.\n"
        "• Pencatatan Ganda         : Data dicatat manual di kertas oleh admin & teknisi, lalu diketik ulang ke spreadsheet Excel.\n"
        "• Tidak Ada Pantauan Aktif : Status perbaikan baru diketahui setelah teknisi pulang membawa berkas fisik ke kantor.\n"
        "• Tanpa Bukti Foto Visual  : Hanya mengandalkan tanda tangan kertas tanpa dokumentasi foto kondisi unit sebelum & sesudah servis."
    )
    ax.text(
        6.0,
        banner_y + 2.0,
        pain_points,
        ha="left",
        va="center",
        fontsize=7.7,
        color="#78350F",
        linespacing=1.28,
        zorder=3,
    )

    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
    plt.savefig(
        "activity_diagram_sistem_berjalan_aquos.png",
        dpi=300,
        facecolor=fig.patch.get_facecolor(),
        bbox_inches="tight",
    )
    plt.close(fig)


def generate_usulan():
    plt.rcParams["font.family"] = "Segoe UI"
    fig, ax = plt.subplots(figsize=(13.5, 18.2), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    fig.patch.set_facecolor("#F8FAFC")

    title_box = FancyBboxPatch(
        (4.0, 92.4),
        92.0,
        6.1,
        boxstyle="round,pad=0.4,rounding_size=0.8",
        facecolor="#0F172A",
        edgecolor="#1E293B",
        linewidth=1.2,
        zorder=2,
    )
    ax.add_patch(title_box)
    ax.text(
        50.0,
        96.0,
        "ACTIVITY DIAGRAM - SISTEM USULAN (TO-BE / AQUOS PLATINUM)",
        ha="center",
        va="center",
        fontsize=14.6,
        fontweight="bold",
        color="#FFFFFF",
        zorder=3,
    )
    ax.text(
        50.0,
        93.8,
        "Alur Pelaporan Teknis & Work Order Digital Berbasis Web PWA dan AI Vision (PT. Sharp Electronics Indonesia)",
        ha="center",
        va="center",
        fontsize=9.1,
        color="#CBD5E1",
        zorder=3,
    )

    L_LEFT, L_WIDTH, L_TOP, L_BOTTOM = 4.0, 92.0, 90.8, 8.8
    L_HEIGHT = L_TOP - L_BOTTOM
    ax.add_patch(
        FancyBboxPatch(
            (L_LEFT, L_BOTTOM),
            L_WIDTH,
            L_HEIGHT,
            boxstyle="round,pad=0.2,rounding_size=0.8",
            facecolor="#FFFFFF",
            edgecolor="#CBD5E1",
            linewidth=1.5,
            zorder=1,
        )
    )

    col_w = L_WIDTH / 2.0  # 46.0 per lane
    col_x0, col_x1 = L_LEFT, L_LEFT + col_w
    ax.plot([col_x1, col_x1], [L_BOTTOM, L_TOP], color="#E2E8F0", linewidth=1.3, zorder=2)

    HEADER_H = 4.6
    headers = [
        {
            "x": col_x0,
            "title": "PENGGUNA (ADMIN / TEKNISI)",
            "role": "Pelaksana Pelaporan Teknis via PWA • Admin: + Kelola Pengguna",
            "color": "#B91C1C",
        },
        {
            "x": col_x1,
            "title": "SISTEM AQUOS PLATINUM",
            "role": "AI Vision (Groq/Gemini) + Tesseract OCR, HTML5 Canvas, DB & Storage",
            "color": "#1D4ED8",
        },
    ]
    for h in headers:
        ax.add_patch(
            patches.Rectangle(
                (h["x"], L_TOP - HEADER_H),
                col_w,
                HEADER_H,
                facecolor=h["color"],
                edgecolor="none",
                zorder=3,
            )
        )
        ax.text(
            h["x"] + col_w / 2,
            L_TOP - 1.7,
            h["title"],
            ha="center",
            va="center",
            fontsize=11.0,
            fontweight="bold",
            color="#FFFFFF",
            zorder=4,
        )
        ax.text(
            h["x"] + col_w / 2,
            L_TOP - 3.3,
            f"[{h['role']}]",
            ha="center",
            va="center",
            fontsize=8.0,
            color="#F1F5F9",
            zorder=4,
        )

    C1 = col_x0 + col_w / 2  # 27.0
    C2 = col_x1 + col_w / 2  # 73.0
    ACT_W, ACT_H = 36.5, 4.8

    # Start Node
    Y_START = 83.8
    ax.add_patch(
        Circle((C1, Y_START), 1.1, facecolor="#0F172A", edgecolor="#64748B", linewidth=1.5, zorder=8)
    )
    ax.text(
        C1 - 2.0,
        Y_START,
        "START",
        ha="right",
        va="center",
        fontsize=7.8,
        fontweight="bold",
        color="#475569",
        zorder=8,
    )

    # Step 1 & 2 (Login & Dashboard)
    Y12 = 78.2
    draw_action_card(
        ax,
        C1,
        Y12,
        ["Masuk (Login) ke Aquos Platinum", "menggunakan email & kata sandi atau Passkey"],
        1,
        tag="Autentikasi",
        tag_theme="green",
        width=ACT_W,
        height=4.5,
    )
    draw_action_card(
        ax,
        C2,
        Y12,
        ["Verifikasi kredensial & tampilkan Dashboard", "(menu Kelola Pengguna tampil khusus Admin)"],
        2,
        tag="Validasi & RBAC",
        tag_theme="blue",
        width=ACT_W,
        height=4.5,
    )

    # Decision 1: Laporan Baru vs Lengkapi Tiket Aktif
    Y_D1 = 70.0
    draw_diamond(ax, C1, Y_D1, ["Jenis Aktivitas", "Pelaporan?"], w=15.0, h=5.0)

    # Branch A (Right -> C2, then down): Laporan Baru (Scan SPK / Manual)
    # Wait: keep user action in C1, AI scan in C2!
    # Left sub-column / right sub-column inside C1 for clean split, OR:
    # Diamond at C1:
    #   - [Tiket Baru] -> Step 3 (C1, Y=62.2): Buka form Tambah Notif (Scan SPK / Manual) -> Decision 2 at Y=54.6: Scan SPK?
    #   - [Lengkapi Tiket] -> Step 3b (C1? Or loop via right edge of C1 to Step 5!)
    # Let's make Step 3a (Buat Laporan Baru via Tambah Notif) & Step 3b (Pilih Tiket Belum Selesai di Dashboard & Buka Detail/Telp/WA/Maps) side-by-side cleanly inside C1!
    # Put 3b (Lengkapi Tiket) on LEFT (X_C1_L) and 3a (Laporan Baru) on RIGHT (X_C1_R)
    # so the arrow from Scan Dokumen? -> No. 4 (C2) NEVER crosses 3b's downward line!
    X_C1_L = 16.5
    X_C1_R = 37.5
    SUB_W = 19.2

    Y3 = 61.8
    draw_action_card(
        ax,
        X_C1_L,
        Y3,
        ["Pilih tiket Belum Selesai,", "cek Detail (WA/Maps) & Edit"],
        "3b",
        tag="Lengkapi Tiket",
        tag_theme="amber",
        width=SUB_W,
        height=4.8,
        fontsize=7.9,
    )
    draw_action_card(
        ax,
        X_C1_R,
        Y3,
        ["Buka Tambah Notif &", "pilih Scan SPK atau Manual"],
        "3a",
        tag="Laporan Baru",
        tag_theme="green",
        width=SUB_W,
        height=4.8,
        fontsize=7.9,
    )

    # Decision 2: Scan SPK? (below 3a at X_C1_R) -> if Ya, goes straight right to C2 Step 4 (NO CROSSING!)
    Y_D2 = 53.2
    draw_diamond(ax, X_C1_R, Y_D2, ["Scan", "Dokumen?"], w=12.6, h=4.8)

    draw_action_card(
        ax,
        C2,
        Y_D2,
        ["Kompresi foto SPK, ekstrak teks via AI Vision", "(Groq/Gemini) atau fallback Tesseract OCR,", "lalu isi kolom formulir otomatis (Auto-Fill)"],
        4,
        tag="AI Vision + OCR",
        tag_theme="purple",
        width=ACT_W,
        height=5.2,
    )

    # Step 5: Inti Pelaporan Teknis (Pengguna)
    Y5 = 43.2
    draw_action_card(
        ax,
        C1,
        Y5,
        ["Isi / lengkapi Pelaporan Teknis: data unit, center,", "jenis kerja, jam mulai–selesai, catatan, Foto Kunjungan", "& Foto Selesai, serta status (Belum Selesai / Selesai)"],
        5,
        tag="Pelaporan Teknis",
        tag_theme="red",
        width=ACT_W,
        height=5.8,
    )

    # Step 6 (Sistem): Kompresi HTML5 Canvas, Storage/S3 & DB
    Y6 = 32.8
    draw_action_card(
        ax,
        C2,
        Y6,
        ["Kompresi foto di peramban via HTML5 Canvas,", "simpan foto ke Storage/S3, simpan/perbarui data di", "PostgreSQL, & segarkan Dashboard secara real-time"],
        6,
        tag="Canvas, S3 & DB",
        tag_theme="blue",
        width=ACT_W,
        height=5.6,
    )

    # Step 7 (Pengguna): Monitor Dashboard & Export CSV
    Y7 = 23.0
    draw_action_card(
        ax,
        C1,
        Y7,
        ["Pantau status pelaporan & kelengkapan foto di", "Dashboard, lalu unduh rekapitulasi CSV / Excel"],
        7,
        tag="Monitor & Ekspor",
        tag_theme="green",
        width=ACT_W,
        height=4.8,
    )

    # End Node
    Y_END = 14.5
    ax.add_patch(Circle((C1, Y_END), 1.55, facecolor="none", edgecolor="#0F172A", linewidth=1.8, zorder=8))
    ax.add_patch(Circle((C1, Y_END), 0.95, facecolor="#0F172A", edgecolor="none", zorder=9))
    ax.text(
        C1,
        Y_END - 2.1,
        "END (SELESAI)",
        ha="center",
        va="top",
        fontsize=7.8,
        fontweight="bold",
        color="#475569",
        zorder=8,
    )

    # Arrows
    draw_flow_arrow(ax, (C1, Y_START - 1.1), (C1, Y12 + 2.25))
    draw_flow_arrow(ax, (C1 + ACT_W / 2, Y12), (C2 - ACT_W / 2, Y12))

    # Step 2 (C2) -> Decision 1 (C1)
    mid_y_2d1 = (Y12 - 2.25 + Y_D1 + 2.5) / 2
    draw_flow_arrow(
        ax,
        (C2, Y12 - 2.25),
        (C1, Y_D1 + 2.5),
        waypoints=[(C2, mid_y_2d1), (C1, mid_y_2d1)],
    )

    # Decision 1 -> 3b (Left, Lanjutan) and 3a (Right, Baru)
    draw_flow_arrow(
        ax,
        (C1 - 7.5, Y_D1),
        (X_C1_L, Y3 + 2.4),
        waypoints=[(X_C1_L, Y_D1)],
    )
    ax.text(X_C1_L + 3.2, Y_D1 + 0.8, "Lanjutan", ha="center", va="bottom", fontsize=7.5, fontweight="bold", color="#9A3412", zorder=8)

    draw_flow_arrow(
        ax,
        (C1 + 7.5, Y_D1),
        (X_C1_R, Y3 + 2.4),
        waypoints=[(X_C1_R, Y_D1)],
    )
    ax.text(X_C1_R - 3.2, Y_D1 + 0.8, "Baru", ha="center", va="bottom", fontsize=7.5, fontweight="bold", color="#166534", zorder=8)

    # 3b -> Step 5 (straight down on left, zero crossing!)
    draw_flow_arrow(ax, (X_C1_L, Y3 - 2.4), (X_C1_L, Y5 + 2.9))

    # 3a -> Decision 2 (right side)
    draw_flow_arrow(ax, (X_C1_R, Y3 - 2.4), (X_C1_R, Y_D2 + 2.4))

    # Decision 2 -> [Ya] -> Step 4 (C2) (straight right, zero crossing!)
    draw_flow_arrow(ax, (X_C1_R + 6.3, Y_D2), (C2 - ACT_W / 2, Y_D2))
    ax.text(
        (X_C1_R + 6.3 + C2 - ACT_W / 2) / 2,
        Y_D2 + 0.8,
        "Ya (Scan SPK)",
        ha="center",
        va="bottom",
        fontsize=7.3,
        fontweight="bold",
        color="#6B21A8",
        bbox=dict(boxstyle="round,pad=0.18", facecolor="#FFFFFF", edgecolor="#E9D5FF", lw=0.7),
        zorder=9,
    )

    # Decision 2 -> [Tidak] -> Step 5 (X_C1_R)
    draw_flow_arrow(ax, (X_C1_R, Y_D2 - 2.4), (X_C1_R, Y5 + 2.9))
    ax.text(
        X_C1_R - 1.0,
        (Y_D2 - 2.4 + Y5 + 2.9) / 2,
        "Tidak\n(Manual)",
        ha="right",
        va="center",
        fontsize=7.3,
        fontweight="bold",
        color="#475569",
        zorder=8,
    )

    # Step 4 (C2) -> Step 5 (right edge of Step 5)
    draw_flow_arrow(
        ax,
        (C2, Y_D2 - 2.6),
        (C1 + ACT_W / 2, Y5 + 1.0),
        waypoints=[(C2, Y5 + 1.0)],
    )

    # Step 5 -> Step 6 (C2)
    draw_flow_arrow(
        ax,
        (C1, Y5 - 2.9),
        (C2 - ACT_W / 2, Y6),
        waypoints=[(C1, Y6)],
    )

    # Step 6 -> Step 7 (C1)
    draw_flow_arrow(
        ax,
        (C2, Y6 - 2.8),
        (C1, Y7 + 2.4),
        waypoints=[(C2, (Y6 - 2.8 + Y7 + 2.4) / 2), (C1, (Y6 - 2.8 + Y7 + 2.4) / 2)],
    )

    # Step 7 -> End
    draw_flow_arrow(ax, (C1, Y7 - 2.4), (C1, Y_END + 1.55))

    # Bottom Banner
    banner_y, banner_h = 1.2, 6.0
    ax.add_patch(
        FancyBboxPatch(
            (4.0, banner_y),
            92.0,
            banner_h,
            boxstyle="round,pad=0.3,rounding_size=0.6",
            facecolor="#F0FDF4",
            edgecolor="#16A34A",
            linewidth=1.2,
            zorder=2,
        )
    )
    ax.text(
        6.0,
        banner_y + 4.4,
        "KEUNGGULAN ALUR PELAPORAN TEKNIS AQUOS PLATINUM:",
        ha="left",
        va="center",
        fontsize=9.0,
        fontweight="bold",
        color="#166534",
        zorder=3,
    )
    benefits = (
        "• Pelaporan Terpadu        : Mendukung pelaporan teknis baru maupun pembaruan tiket aktif (Belum Selesai -> Selesai) dalam satu alur.\n"
        "• AI Vision & OCR Fallback : Pindai SPK fisik via Groq/Gemini (otomatis beralih ke Tesseract.js saat offline) memangkas input manual.\n"
        "• Peran Seragam & Ringkas  : Admin & Teknisi berbagi alur pelaporan penuh; pembeda hak akses hanya pada menu Kelola Pengguna (Admin).\n"
        "• Foto Kompresi & Ekspor   : Foto kunjungan/selesai otomatis dikompresi (HTML5 Canvas) ke storage/S3 dan siap diekspor ke CSV/Excel."
    )
    ax.text(
        6.0,
        banner_y + 2.0,
        benefits,
        ha="left",
        va="center",
        fontsize=7.6,
        color="#14532D",
        linespacing=1.28,
        zorder=3,
    )

    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
    plt.savefig(
        "activity_diagram_sistem_usulan_aquos.png",
        dpi=300,
        facecolor=fig.patch.get_facecolor(),
        bbox_inches="tight",
    )
    plt.close(fig)


if __name__ == "__main__":
    generate_berjalan()
    generate_usulan()
    print("Generated activity_diagram_sistem_berjalan_aquos.png and activity_diagram_sistem_usulan_aquos.png")
