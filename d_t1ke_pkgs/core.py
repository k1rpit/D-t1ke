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

        
    def verify_path(*,path: str,bat_num='0'):
        def decorator(func):
            def inner_check(*argv,**kwargs):
                if not Path(path).exists():
                    print(f"{theme.S_RED}Path not found:\t'{path}'!{theme.END}")
                    res = False
                else:
                    res = func(*argv,**kwargs)
                return res
            return inner_check
        return decorator



class LoolforDataPowerBat:
    @_InternalDecorators.verify_os
    @_InternalDecorators.verify_path(path='/sys/class/power_supply/BAT0/capacity')
    @_InternalDecorators.verify_path(path='/sys/class/power_supply/BAT0/status')
    @_InternalDecorators.verify_path(path='/sys/class/power_supply/BAT0/capacity_level')
    def __call__(self) -> str | None:

        PATH_BAT = Path('/sys/class/power_supply/BAT0/capacity')
        PATH_BAT_ST = Path('/sys/class/power_supply/BAT0/status')
        PATH_BAT_L = Path('/sys/class/power_supply/BAT0/capacity_level')
        data_bat = PATH_BAT.read_text(encoding='utf-8')
        data_bat_st = PATH_BAT_ST.read_text(encoding='utf-8')
        data_bat_l = PATH_BAT_L.read_text(encoding='utf-8')
   
        return data_bat,data_bat_st,data_bat_l



        

