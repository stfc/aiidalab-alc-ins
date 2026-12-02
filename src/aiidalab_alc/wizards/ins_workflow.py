"""Widgets for configuring the INS workflow."""

import ipywidgets as ipw  # pyright: ignore[reportMissingImports]
import traitlets as tl  # pyright: ignore[reportMissingImports]

from aiidalab_alc.models.workflow_model import WorkflowCalculationModel


class INSOptionsWidget(ipw.VBox):
    """Widget for selecting the INS input options."""

    def __init__(self, model: WorkflowCalculationModel, **kwargs):
        """
        INSOptionsWidget constructor.

        Parameters
        ----------
        model : WorkflowCalculationModel
            The model that defines the data related to this step in the setup wizard.
        **kwargs :
            Keyword arguments passed to the parent class's constructor.
        """
        super().__init__(**kwargs)
        self.model = model
        self.rendered = False

        self.header = ipw.HTML(
            """
            <h3> INS Calculation </h3>
            """,
            layout={"margin": "auto"},
        )

        style = {"description_width": "initial"}
        self.points_input = ipw.BoundedFloatText(
            value=self.model.ins_spacing,
            min=0.0001,
            max=1,
            step=0.001,
            description=" q-spacing:",
            style=style,
            disabled=False,
            layout=ipw.Layout(width="80%"),
        )
        tl.link((self.points_input, "value"), (self.model, "ins_spacing"))

        self.resins_qspacing_input = ipw.BoundedFloatText(
            value=self.model.ins_resins_qspacing,
            min=0.0001,
            max=1,
            step=0.01,
            description="q-spacing RESINS/TOSCA:",
            style=style,
            disabled=False,
            layout=ipw.Layout(width="80%"),
        )
        tl.link(
            (self.resins_qspacing_input, "value"), (self.model, "ins_resins_qspacing")
        )

        self.resins_energy_spacing_input = ipw.BoundedFloatText(
            value=self.model.ins_resins_energy_spacing,
            min=0.0001,
            max=10,
            step=1,
            description="Energy Spacing RESINS/TOSCA:",
            style=style,
            disabled=False,
            layout=ipw.Layout(width="80%"),
        )
        tl.link(
            (self.resins_energy_spacing_input, "value"),
            (self.model, "ins_resins_energy_spacing"),
        )

        self.temperature_input = ipw.BoundedFloatText(
            value=self.model.ins_temperature,
            min=0.0001,
            max=1000,
            step=1,
            description="Temperature, K:",
            style=style,
            disabled=False,
            layout=ipw.Layout(width="80%"),
        )
        tl.link((self.temperature_input, "value"), (self.model, "ins_temperature"))

        self.dos_qspacing_input = ipw.BoundedFloatText(
            value=self.model.ins_dos_qspacing,
            min=0.0001,
            max=1,
            step=0.01,
            description="q-spacing for DOS:",
            style=style,
            disabled=False,
            layout=ipw.Layout(width="80%"),
        )
        tl.link((self.dos_qspacing_input, "value"), (self.model, "ins_dos_qspacing"))

        self.energy_spacing_input = ipw.BoundedFloatText(
            value=self.model.ins_dos_energy_spacing,
            min=0.0001,
            max=1000,
            step=1,
            description="Energy Spacing for DOS, meV:",
            style=style,
            disabled=False,
            layout=ipw.Layout(width="80%"),
        )
        tl.link(
            (self.energy_spacing_input, "value"), (self.model, "ins_dos_energy_spacing")
        )
        self.calculate_band_structure_chk = ipw.Checkbox(
            value=True,
            description="band structure calculation",
            indent=True,
            disabled=True,
        )
        # self.calculate_ins_chk = ipw.Checkbox(
        #    value=False, description="Calculate INS", indent=True
        # )
        self.calculate_resins_chk = ipw.Checkbox(
            value=False, description="Calculate RESINS/TOSCA ", indent=True
        )

        self.submit_btn = ipw.Button(
            description="Submit Options",
            disabled=False,
            button_style="success",
            tooltip="Submit the INS workflow configuration",
            icon="check",
            layout={"margin": "auto", "width": "60%"},
        )
        self.submit_btn.on_click(self._submit)

        self._update_inputs()

        # tl.link(
        #     (self.calculate_band_structure_chk, "value"),
        #     (self.model, "calculate_band_structure"),
        # )
        # tl.link((self.calculate_ins_chk, "value"), (self.model, "calculate_ins"))
        tl.link((self.calculate_resins_chk, "value"), (self.model, "calculate_resins"))

        return

    def _submit(self, _):
        """Store the MLIP parameters in the MLIP/INS workflow model."""
        # self.error_output.value = ""
        # if not self.model.force_field:
        #    self.error_output.value = """
        #        <div style="background-color: #f8d7da; color: #721c24;
        #            padding: 10px; border: 1px solid #f5c6cb;
        #            border-radius: 5px;">
        #            <strong>Error:</strong> No MLIP force field file provided.
        #        </div>"""
        #    return
        self.submit_btn.description = "Submitted INS Options"
        self.submit_btn.disabled = True
        self.calculate_band_structure_chk.disabled = True
        self.energy_spacing_input.disabled = True
        self.temperature_input.disabled = True
        self.points_input.disabled = True
        self.dos_qspacing_input.disabled = True
        self.resins_qspacing_input.disabled = True
        self.resins_energy_spacing_input.disabled = True
        # self.calculate_ins_chk.disabled = True
        self.calculate_resins_chk.disabled = True
        self.model.submitted = True
        return

    def _update_inputs(self, _=None) -> None:
        """Lay out the INS option widgets."""
        self.children = [
            self.header,
            self.points_input,
            self.temperature_input,
            self.dos_qspacing_input,
            self.energy_spacing_input,
            self.resins_qspacing_input,
            self.resins_energy_spacing_input,
            self.calculate_band_structure_chk,
            # self.calculate_ins_chk,
            self.calculate_resins_chk,
            self.submit_btn,
        ]

    def render(self):
        """Render the options widget contents if not already rendered."""
        if self.rendered:
            return

        self.rendered = True
        return

    def disable(self, val: bool) -> None:
        """Disable the input fields."""
        for child in self.children:
            child.disabled = val
        return
