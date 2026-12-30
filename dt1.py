from d_t1ke_pkgs.core import LoolforDataPowerBat
from d_t1ke_pkgs.theme import BLUE,S_GREEN,UND,END
from sys import exit

def main() -> None:
    data_bat = LoolforDataPowerBat()()
    if data_bat:
        print(f'{BLUE}{UND} Capacity level{END}\t{S_GREEN}{data_bat[2].strip()}{END}')
        print(f'{BLUE}{UND}Battery level:{END}\t{S_GREEN}{data_bat[0].strip()}%{END}')
        print(f'{BLUE}{UND}Battery status:{END}\t{S_GREEN}{data_bat[1].strip()}{END}')
        
    else:
        exit()
    


if __name__ == "__main__":
    main()