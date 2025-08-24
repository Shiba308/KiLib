#%%
import pcbnew


# %%
import pcbnew
path = 'C:/Users/Spencer/OneDrive/Documents/rpi_I2C/rpi_I2C.kicad_pcb'
board = pcbnew.LoadBoard(path)

footprint = board.FindFootprintByReference("J1")

new_x = pcbnew.FromMM(50)  
new_y = pcbnew.FromMM(30)  

footprint.SetPosition(pcbnew.VECTOR2I(new_x, new_y))

pcbnew.SaveBoard('C:/Users/Spencer/OneDrive/Documents/rpi_I2C/rpi_I2C.kicad_pcb', board)
# %%
