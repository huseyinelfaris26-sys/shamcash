import flet as ft


BACKGROUND = "#1B1D2E"
CARD = "#293147"
PRIMARY = "#8299E6"
TEXT = "#F3F3F7"
MUTED = "#B9BDCA"


def build_setup():
    return ft.SafeArea(
        expand=True,
        content=ft.Container(
            expand=True,
            alignment=ft.Alignment.CENTER,
            padding=ft.Padding.symmetric(horizontal=24, vertical=32),
            bgcolor=BACKGROUND,
            content=ft.Column(
                expand=True,
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=20,
                controls=[
                    ft.Icon(ft.Icons.ACCOUNT_BALANCE_WALLET, size=64, color=PRIMARY),
                    ft.Text("ShamCash", size=30, weight=ft.FontWeight.BOLD, color=TEXT),
                    ft.Container(
                        width=520,
                        padding=ft.Padding.all(22),
                        border_radius=20,
                        bgcolor=CARD,
                        content=ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=14,
                            controls=[
                                ft.Icon(ft.Icons.LOCK_OUTLINE, size=30, color=PRIMARY),
                                ft.Text(
                                    "المحفظة غير مفعّلة بعد",
                                    size=21,
                                    weight=ft.FontWeight.BOLD,
                                    color=TEXT,
                                    text_align=ft.TextAlign.CENTER,
                                ),
                                ft.Text(
                                    "التطبيق جاهز للتثبيت والتشغيل. لن تظهر أرصدة أو حسابات وهمية، "
                                    "ولا يمكن تسجيل الدخول أو تنفيذ عمليات مالية قبل ربط خادم "
                                    "موثوق ومزوّد الدفع المعتمد.",
                                    size=15,
                                    color=MUTED,
                                    text_align=ft.TextAlign.CENTER,
                                ),
                                ft.Divider(color="#3A4057"),
                                ft.Text(
                                    "حالة الخدمة: بانتظار إعداد الاتصال الآمن",
                                    size=13,
                                    color=PRIMARY,
                                    text_align=ft.TextAlign.CENTER,
                                ),
                            ],
                        ),
                    ),
                    ft.Text(
                        "لا تدخل بيانات مالية أو كلمات مرور حقيقية في هذه النسخة.",
                        size=12,
                        color=MUTED,
                        text_align=ft.TextAlign.CENTER,
                    ),
                ],
            ),
        ),
    )
