# module_caller.py
"""Module caller for <app_title>."""

from psiutils.module_caller import ModuleCaller as ModuleCallerBase


class ModuleCaller(ModuleCallerBase):
    def __init__(self, parsed_args: dict) -> None:
        self.modules = {
            "config": (self._config, None),
        }

    def _config(self) -> None:
        print("Calling... config")
        # dlg = ConfigFrame(self)
        # self.root.wait_window(dlg.root)
