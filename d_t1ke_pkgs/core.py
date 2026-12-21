from pathlib import Path
from platform import system

from . import theme

class _InternalDecorators:
    def verify_os(func):

        def inner_check(*argv,**kwargs):
            if not system() == 'Linux':
                print(f'{theme.S_RED}This isn"t Linux!{theme.END}')
            else:
                res = func(*argv,**kwargs)
                return res
        return inner_check

        
    def verify_path(func):

        def inner_check(*argv,**kwargs):
            if not Path('/sys/class/power_supply/BAT0/capacity').exists():
                print(f"{theme.S_RED}Path not found:\t'/sys/class/power_supply/BAT0/capacity'!{theme.END}")
            else:
                res = func(*argv,**kwargs)
                return res
        return inner_check





class LoolforDataPowerBat:
    @_InternalDecorators.verify_os
    @_InternalDecorators.verify_path
    def __call__(self) -> str | None:

        PATH_BAT = Path('/sys/class/power_supply/BAT0/capacity')
        data_bat = PATH_BAT.read_text(encoding='utf-8')
        
        return data_bat

        
