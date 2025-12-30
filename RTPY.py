import time

class RTOS :

    FIFO    =   []
    timmer  =   0.0

class task:

    def __init__(self, fun_ptr, time = 1):
        
        self.ptr    =   fun_ptr
        self.time   =   time
        


