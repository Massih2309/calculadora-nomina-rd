import reflex as rx

class Estado(rx.State):
    sueldo_input: str = "0"
    otros_input: str = "0"
    
    @rx.var
    def sueldo_bruto(self) -> float:
        try:
            return float(self.sueldo_input) if self.sueldo_input else 0.0
        except:
            return 0.0

    @rx.var
    def otros_descuentos(self) -> float:
        try:
            return float(self.otros_input) if self.otros_input else 0.0
        except:
            return 0.0

    @rx.var
    def tss(self) -> float:
        return round(self.sueldo_bruto * 0.0591, 2)

    @rx.var
    def isr(self) -> float:
        base = self.sueldo_bruto - self.tss
        return round(base * 0.15, 2) if base > 34685 else 0.0

    @rx.var
    def bono(self) -> float:
        return round(self.sueldo_bruto * 0.0833, 2)

    @rx.var
    def neto(self) -> float:
        return round((self.sueldo_bruto + self.bono) - (self.tss + self.isr + self.otros_descuentos), 2)

def index():
    return rx.center(
        rx.vstack(
            # Título principal
            rx.heading("Calculadora Nómina RD", size="8", color="white", margin_bottom="0.2em"),
            rx.text("DO", color="white", font_weight="bold", margin_bottom="1.5em"),
            
            # Formulario
            rx.vstack(
                rx.text("Sueldo Bruto Mensual (RD$):", color="#94a3b8", font_size="0.9em", width="100%"),
                rx.input(
                    on_change=Estado.set_sueldo_input, 
                    value=Estado.sueldo_input, 
                    width="100%", 
                    bg="#1e293b", 
                    color="#4ade80", # Verde para los números de entrada
                    border_color="#334155"
                ),
                
                rx.text("Otros Descuentos (RD$):", color="#94a3b8", font_size="0.9em", width="100%", margin_top="0.5em"),
                rx.input(
                    on_change=Estado.set_otros_input, 
                    value=Estado.otros_input, 
                    width="100%", 
                    bg="#1e293b", 
                    color="#4ade80", 
                    border_color="#334155"
                ),
                width="100%",
                spacing="1",
            ),
            
            rx.divider(border_color="#334155", margin_y="1.5em"),
            
            # Desglose de impuestos
            rx.vstack(
                rx.hstack(rx.text("Seguridad Social (TSS):", color="#94a3b8"), rx.spacer(), rx.text(f"RD$ {Estado.tss}", color="#ef4444")),
                rx.hstack(rx.text("Retención ISR:", color="#94a3b8"), rx.spacer(), rx.text(f"RD$ {Estado.isr}", color="#ef4444")),
                rx.hstack(rx.text("Bonificación (+):", color="#94a3b8"), rx.spacer(), rx.text(f"RD$ {Estado.bono}", color="#22c55e")),
                width="100%",
                spacing="3",
            ),
            
            # Cuadro de Sueldo Neto Estilo Neón
            rx.box(
                rx.vstack(
                    rx.text("TOTAL NETO A RECIBIR:", font_size="0.9em", color="white", font_weight="bold"),
                    rx.heading(
                        f"RD$ {Estado.neto}", 
                        size="9", 
                        color="#60a5fa", # Azul cielo brillante
                        text_shadow="0 0 15px rgba(96, 165, 250, 0.4)"
                    ),
                    spacing="2",
                ),
                padding="2em", 
                bg="#0f172a", 
                border_radius="lg", 
                width="100%", 
                text_align="center",
                border="1px solid #1e40af",
                margin_top="1.5em"
            ),
            
            spacing="1", 
            padding="3em", 
            bg="#020617", # Fondo oscuro de la tarjeta
            border_radius="25px", 
            width="450px",
            border="1px solid #1e293b",
            box_shadow="0 25px 50px -12px rgba(0, 0, 0, 0.5)"
        ),
        padding_top="5em",
        min_height="100vh",
        bg="black" # Fondo de pantalla negro
    )

app = rx.App()
app.add_page(index)