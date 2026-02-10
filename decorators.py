import time
from datetime import datetime

def time_dec(base_fn):
    def enhanced_fn(*args,**kwrgs):
        start_time=time.time()
        base_fn(*args,**kwrgs)
        end_time=time.time()
        print(f"total time taken to complete the job : {end_time -start_time}")
    return enhanced_fn
@time_dec
def brew_tea():
    print(f"brewing tea. ...")
    time.sleep(1)
    print("tea is ready.")

@time_dec
def brew_specific_tea(tea_type,sleep_time):
    print(f"brewing {tea_type} tea. ...")
    time.sleep(sleep_time)
    print(f"{tea_type} tea is ready.")

# def prpeare_coffee():
#     print("brewing coffee...")
#     time.sleep(1)
#     print("cofee is ready to consume")
brew_tea()
brew_specific_tea("Assam",1)
brew_specific_tea(tea_type="TajMahal",sleep_time=1)