from manim import *
import random


BACKGROUND = "#061426"
ELECTRIC_BLUE = "#168BFF"
CYAN = "#55DDF5"
PALE_BLUE = "#DCEAF5"
ORANGE = "#FF9E43"
SUCCESS = "#55E6B0"
MATH_FONT = "Cambria Math"


def build_rocket():
    body = RoundedRectangle(
        width=0.72,
        height=2.0,
        corner_radius=0.22,
        color=PALE_BLUE,
        fill_color=PALE_BLUE,
        fill_opacity=1,
    )
    nose = Triangle(
        color="#FF654F",
        fill_color="#FF654F",
        fill_opacity=1,
    ).scale(0.42).next_to(body, UP, buff=-0.04)

    left_fin = Polygon(
        [-0.29, -0.55, 0],
        [-0.7, -1.05, 0],
        [-0.29, -1.05, 0],
        color="#FF654F",
        fill_color="#FF654F",
        fill_opacity=1,
    )
    right_fin = Polygon(
        [0.29, -0.55, 0],
        [0.7, -1.05, 0],
        [0.29, -1.05, 0],
        color="#FF654F",
        fill_color="#FF654F",
        fill_opacity=1,
    )
    window_rim = Circle(
        radius=0.23,
        color=ELECTRIC_BLUE,
        fill_color=ELECTRIC_BLUE,
        fill_opacity=1,
    ).shift(UP * 0.3)
    window = Circle(
        radius=0.16,
        color=CYAN,
        fill_color="#A7F3FF",
        fill_opacity=1,
    ).shift(UP * 0.3)
    engine = RoundedRectangle(
        width=0.34,
        height=0.18,
        corner_radius=0.05,
        color="#879BB0",
        fill_color="#879BB0",
        fill_opacity=1,
    ).next_to(body, DOWN, buff=-0.02)
    bands = VGroup(
        Line([-0.34, 0.7, 0], [0.34, 0.7, 0], color=ELECTRIC_BLUE, stroke_width=3),
        Line([-0.34, -0.48, 0], [0.34, -0.48, 0], color=ELECTRIC_BLUE, stroke_width=3),
    )
    rocket = VGroup(
        left_fin,
        right_fin,
        body,
        nose,
        engine,
        bands,
        window_rim,
        window,
    )
    rocket.move_to(LEFT * 2.7 + DOWN * 0.55)

    flame = Triangle(
        color=ORANGE,
        fill_color="#FFD166",
        fill_opacity=0.9,
    ).scale(0.38).rotate(PI).next_to(rocket, DOWN, buff=-0.05)
    flame.set_stroke(color=ORANGE, width=2)
    return rocket, flame


def build_launchpad():
    platform = Line(
        LEFT * 4.5 + DOWN * 2.35,
        LEFT * 0.9 + DOWN * 2.35,
        color="#8AB5D8",
        stroke_width=7,
    )
    tower_x = -1.75
    tower = VGroup(
        Line([tower_x, -2.35, 0], [tower_x, 1.55, 0], color="#2878A8", stroke_width=4),
        Line([tower_x - 0.35, -2.35, 0], [tower_x - 0.35, 1.55, 0], color="#174C75", stroke_width=2),
        Line([tower_x - 0.48, 1.15, 0], [tower_x + 0.35, 1.15, 0], color="#2878A8", stroke_width=4),
        Line([tower_x - 0.48, 0.25, 0], [tower_x + 0.35, 0.25, 0], color="#2878A8", stroke_width=4),
        Line([tower_x - 0.48, -0.65, 0], [tower_x + 0.35, -0.65, 0], color="#2878A8", stroke_width=4),
    )
    braces = VGroup(
        Line([tower_x - 0.35, -1.4, 0], [tower_x, -0.65, 0], color="#174C75", stroke_width=2),
        Line([tower_x, -0.65, 0], [tower_x - 0.35, 0.25, 0], color="#174C75", stroke_width=2),
        Line([tower_x - 0.35, 0.25, 0], [tower_x, 1.15, 0], color="#174C75", stroke_width=2),
    )
    return VGroup(platform, tower, braces)


def build_posterior_surface(axes, n):
    def density(theta, depth):
        value = 1.0 if n == 0 else (n + 1) * theta**n
        return axes.c2p(theta, depth, value)

    surface = Surface(
        density,
        u_range=(0, 1),
        v_range=(-0.34, 0.34),
        resolution=(48, 8),
        fill_color="#1266B3",
        fill_opacity=0.78,
        checkerboard_colors=False,
        stroke_color=CYAN,
        stroke_width=0.55,
    )
    surface.set_shade_in_3d(True)
    return surface


class Mision(ThreeDScene):
    def construct(self):
        self.camera.background_color = BACKGROUND
        self.set_camera_orientation(phi=0, theta=-90 * DEGREES)

        rng = random.Random(10)
        stars = VGroup(
            *[
                Dot(
                    point=[rng.uniform(-7, 7), rng.uniform(-3.8, 3.8), 0],
                    radius=rng.uniform(0.008, 0.022),
                    color="#B5E9FF",
                ).set_opacity(rng.uniform(0.3, 0.8))
                for _ in range(85)
            ]
        )
        self.add(stars)

        rocket, flame = build_rocket()
        launchpad = build_launchpad()
        title = Text(
            "MISIÓN: EVALUAR LA FIABILIDAD DE UN COHETE",
            font_size=30,
            weight=BOLD,
            color=PALE_BLUE,
        ).to_edge(UP, buff=0.28)
        question = Text(
            "¿Qué tan probable es que nuestro cohete\ntenga un lanzamiento exitoso?",
            font_size=26,
            color=CYAN,
            line_spacing=0.9,
        ).move_to([2.85, 1.55, 0])
        theta_panel = RoundedRectangle(
            width=5.1,
            height=1.35,
            corner_radius=0.18,
            color=ELECTRIC_BLUE,
            fill_color="#0A2440",
            fill_opacity=0.9,
        ).move_to([2.85, -0.25, 0])
        theta_value = Text("θ ∈ [0, 1]", font_size=38, color=CYAN)
        theta_note = Text(
            "θ representa la probabilidad de éxito",
            font_size=17,
            color=PALE_BLUE,
        )
        theta_content = VGroup(theta_value, theta_note).arrange(DOWN, buff=0.08)
        theta_content.move_to(theta_panel)
        caption = Text(
            "Cada lanzamiento se modela como un ensayo Bernoulli independiente.",
            font_size=18,
            color=PALE_BLUE,
        ).to_edge(DOWN, buff=0.3)

        self.play(FadeIn(launchpad), FadeIn(rocket, shift=UP), FadeIn(flame))
        self.play(Write(title), FadeIn(question), FadeIn(theta_panel), FadeIn(theta_content))
        self.play(FadeIn(caption))
        self.wait(1.5)

        self.play(
            FadeOut(question),
            FadeOut(theta_panel),
            FadeOut(theta_content),
            Transform(
                caption,
                Text(
                    "Observamos varios lanzamientos independientes y todos tienen éxito.",
                    font_size=18,
                    color=PALE_BLUE,
                ).move_to(caption),
            ),
        )

        trials_title = Text(
            "REGISTRO DE LANZAMIENTOS",
            font_size=22,
            weight=BOLD,
            color=CYAN,
        ).move_to([3.15, 2.35, 0])
        self.play(FadeIn(trials_title))
        trial_cards = VGroup()
        for index in range(5):
            x_position = 0.75 + index * 1.18
            card = RoundedRectangle(
                width=1.02,
                height=0.92,
                corner_radius=0.12,
                color="#2375A8",
                fill_color="#0A2440",
                fill_opacity=0.85,
            ).move_to([x_position, 1.25, 0])
            number = Text(str(index + 1), font_size=17, color=PALE_BLUE)
            check = Text("✓ ÉXITO", font_size=12, color=SUCCESS)
            number.move_to(card.get_center() + UP * 0.18)
            check.move_to(card.get_center() + DOWN * 0.2)
            trial = VGroup(card, number, check)
            trial_cards.add(trial)
            self.play(FadeIn(trial, scale=0.82), run_time=0.28)
        self.play(Indicate(trial_cards, color=SUCCESS, scale_factor=1.02))

        model_heading = Text(
            "ACTUALIZACIÓN BAYESIANA",
            font_size=21,
            weight=BOLD,
            color=CYAN,
        ).move_to([3.1, 2.25, 0])
        formula_specs = [
            ("PRIOR UNIFORME", "π(θ) = 1"),
            ("n ÉXITOS CONSECUTIVOS", "P(datos | θ) = θ^n"),
            ("POSTERIOR NORMALIZADA", "πₙ(θ) = (n + 1) θⁿ"),
        ]
        formula_cards = VGroup()
        card_centers = [0.05, -1.0, -2.05]
        for (label, formula), y_position in zip(formula_specs, card_centers):
            card = RoundedRectangle(
                width=5.7,
                height=0.82,
                corner_radius=0.12,
                color="#195C91",
                fill_color="#091D34",
                fill_opacity=0.88,
            ).move_to([3.1, y_position, 0])
            label_text = Text(label, font_size=12, color="#8AB5D8")
            if "πₙ" in formula:
                formula_text = Text(
                    formula,
                    font_size=25,
                    color=PALE_BLUE,
                    font=MATH_FONT,
                )
            else:
                formula_text = Text(formula, font_size=25, color=PALE_BLUE)
            VGroup(label_text, formula_text).arrange(DOWN, buff=0.02).move_to(card)
            formula_cards.add(VGroup(card, label_text, formula_text))

        self.play(FadeOut(trials_title), FadeIn(model_heading))
        for formula_card in formula_cards:
            self.play(FadeIn(formula_card, shift=RIGHT * 0.12), run_time=0.55)
        self.play(
            Transform(
                caption,
                Text(
                    "La evidencia actualiza la distribución de θ, no predice con certeza cada vuelo.",
                    font_size=18,
                    color=PALE_BLUE,
                ).move_to(caption),
            )
        )
        self.wait(1.5)

        self.play(
            FadeOut(title),
            FadeOut(launchpad),
            FadeOut(rocket),
            FadeOut(flame),
            FadeOut(model_heading),
            FadeOut(formula_cards),
            FadeOut(trial_cards),
            FadeOut(caption),
            FadeOut(stars),
        )
        self.move_camera(
            phi=67 * DEGREES,
            theta=-48 * DEGREES,
            zoom=0.9,
            run_time=1.2,
        )

        axes = ThreeDAxes(
            x_range=[0, 1, 0.2],
            y_range=[-0.5, 0.5, 0.5],
            z_range=[0, 32, 8],
            x_length=5.7,
            y_length=1.15,
            z_length=3.0,
            axis_config={"color": "#2474A9", "stroke_width": 1.5},
            z_axis_config={"color": CYAN, "stroke_width": 1.8},
        ).shift(LEFT * 2.45 + DOWN * 0.5)

        f_segment = Line(
            axes.c2p(0, -0.43, 0),
            axes.c2p(0.9, -0.43, 0),
            color=ELECTRIC_BLUE,
            stroke_width=8,
        )
        g_segment = Line(
            axes.c2p(0.9, -0.43, 0),
            axes.c2p(1, -0.43, 0),
            color=CYAN,
            stroke_width=8,
        )
        density_surface = build_posterior_surface(axes, 0)

        panel = RoundedRectangle(
            width=6.0,
            height=5.45,
            corner_radius=0.18,
            color="#1B5785",
            fill_color="#071A2E",
            fill_opacity=0.95,
        ).move_to([3.8, 0.05, 0])
        panel_texts = [
            Text("PORTMANTEAU EN [0, 1]", font_size=19, weight=BOLD, color=CYAN).move_to([3.8, 2.35, 0]),
            Text("G = (0.9, 1]  |  abierto", font_size=16, color=CYAN).move_to([3.8, 1.72, 0]),
            Text("F = [0, 0.9]  |  cerrado", font_size=16, color=ELECTRIC_BLUE).move_to([3.8, 0.68, 0]),
            Text("μ(G) ≤ lim inf μₙ(G)", font_size=16, color=CYAN, font=MATH_FONT).move_to([3.8, -0.58, 0]),
            Text("lim sup μₙ(F) ≤ μ(F)", font_size=16, color=ELECTRIC_BLUE, font=MATH_FONT).move_to([3.8, -1.05, 0]),
            Text("En el límite: μ(G) = 1,  μ(F) = 0", font_size=14, color=PALE_BLUE).move_to([3.8, -1.65, 0]),
        ]
        chart_title = Text(
            "DENSIDAD POSTERIOR",
            font_size=18,
            weight=BOLD,
            color=CYAN,
        ).move_to([-1.5, 3.2, 0])
        n_display = Text("n = 0", font_size=20, color=PALE_BLUE).move_to([-1.5, 2.75, 0])
        theta_axis_label = Text(
            "θ: probabilidad de éxito",
            font_size=16,
            color=PALE_BLUE,
        ).move_to([-2.3, -3.1, 0])
        z_axis_label = Text(
            "densidad",
            font_size=15,
            color=PALE_BLUE,
        ).rotate(PI / 2).move_to([-5.7, 0.0, 0])
        p_g_display = Text(
            "μₙ(G) = 1 - 0.9^(n+1) = 0.100",
            font_size=13,
            color=CYAN,
            font=MATH_FONT,
        ).move_to([3.8, 1.3, 0])
        p_f_display = Text(
            "μₙ(F) = 0.9^(n+1) = 0.900",
            font_size=13,
            color=PALE_BLUE,
            font=MATH_FONT,
        ).move_to([3.8, 0.26, 0])
        conclusion_caption = Text(
            "Al aumentar n, la posterior concentra su masa cada vez más cerca de θ = 1.",
            font_size=17,
            color=PALE_BLUE,
        ).to_edge(DOWN, buff=0.25)

        self.add_fixed_in_frame_mobjects(
            panel,
            *panel_texts,
            chart_title,
            n_display,
            theta_axis_label,
            z_axis_label,
            p_g_display,
            p_f_display,
            conclusion_caption,
        )
        self.play(
            Create(axes),
            FadeIn(density_surface),
            Create(f_segment),
            Create(g_segment),
            run_time=1.5,
        )
        self.play(FadeIn(chart_title), FadeIn(n_display))
        self.wait(0.7)

        sample_sizes = [0, 1, 3, 7, 15, 30]
        for n in sample_sizes[1:]:
            probability_g = 1 - 0.9 ** (n + 1)
            probability_f = 0.9 ** (n + 1)
            new_surface = build_posterior_surface(axes, n)
            self.play(
                Transform(density_surface, new_surface),
                Transform(
                    n_display,
                    Text(f"n = {n}", font_size=20, color=PALE_BLUE).move_to(n_display),
                ),
                Transform(
                    p_g_display,
                    Text(
                        f"μₙ(G) = 1 - 0.9^(n+1) = {probability_g:.3f}",
                        font_size=13,
                        color=CYAN,
                        font=MATH_FONT,
                    ).move_to(p_g_display),
                ),
                Transform(
                    p_f_display,
                    Text(
                        f"μₙ(F) = 0.9^(n+1) = {probability_f:.3f}",
                        font_size=13,
                        color=PALE_BLUE,
                        font=MATH_FONT,
                    ).move_to(p_f_display),
                ),
                run_time=0.85,
            )
        limit_marker = DashedLine(
            axes.c2p(1, 0, 0),
            axes.c2p(1, 0, 31),
            color=CYAN,
            dash_length=0.08,
            stroke_width=2,
        )
        limit_label = Text("δ₁", font_size=22, color=CYAN, font=MATH_FONT).move_to([0.25, 2.25, 0])
        self.add_fixed_in_frame_mobjects(limit_label)
        self.play(Create(limit_marker), FadeIn(limit_label), run_time=0.8)
        self.wait(2)

        self.play(
            FadeOut(panel),
            *[FadeOut(item) for item in panel_texts],
            FadeOut(chart_title),
            FadeOut(n_display),
            FadeOut(theta_axis_label),
            FadeOut(z_axis_label),
            FadeOut(p_g_display),
            FadeOut(p_f_display),
            FadeOut(conclusion_caption),
            FadeOut(axes),
            FadeOut(density_surface),
            FadeOut(f_segment),
            FadeOut(g_segment),
            FadeOut(limit_marker),
            FadeOut(limit_label),
            run_time=0.8,
        )
        self.move_camera(
            phi=0,
            theta=-90 * DEGREES,
            zoom=1,
            run_time=1.0,
        )

        stars.set_opacity(0.55)
        self.add(stars)
        rocket, flame = build_rocket()
        launchpad = build_launchpad()
        final_title = Text(
            "CONVERGENCIA DÉBIL",
            font_size=27,
            weight=BOLD,
            color=CYAN,
        ).move_to([2.9, 2.45, 0])
        limit_equation = Text("μₙ ⇒ δ₁", font_size=48, color=PALE_BLUE, font=MATH_FONT).move_to([2.9, 1.55, 0])
        final_explanation = Text(
            "Bajo este modelo y los éxitos observados,\n"
            "la posterior se concentra cerca de θ = 1.",
            font_size=19,
            color=PALE_BLUE,
            line_spacing=0.9,
        ).move_to([2.9, 0.35, 0])
        caution = Text(
            "Esto no demuestra que la fiabilidad real sea exactamente 1.",
            font_size=15,
            color="#8AB5D8",
        ).move_to([2.9, -1.0, 0])
        final_caption = Text(
            "La evidencia actualiza lo que creemos sobre θ; no elimina la incertidumbre.",
            font_size=17,
            color=PALE_BLUE,
        ).to_edge(DOWN, buff=0.3)

        self.play(FadeIn(launchpad), FadeIn(rocket), FadeIn(flame))
        self.play(
            FadeIn(final_title),
            Write(limit_equation),
            FadeIn(final_explanation, shift=UP * 0.1),
            FadeIn(caution),
            FadeIn(final_caption),
        )
        self.wait(1)
        self.play(
            rocket.animate.shift(UP * 5.2),
            flame.animate.shift(UP * 5.2).scale(1.12),
            run_time=3,
            rate_func=linear,
        )
        self.play(FadeOut(rocket), FadeOut(flame), run_time=0.5)
        self.wait(2)
