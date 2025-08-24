#%%

from netlist_classes import *

f1 = 'C:/Users/Spencer/OneDrive/Documents/rpi_I2C/rpi_I2C.net'
f2 = 'C:/Users/Spencer/OneDrive/Documents/Tuner/GuitarTuner/GuitarTuner.net'

net = open(f2, 'r')

netlist = net.readlines()


def open_netlist(path):
    net = open(f2, 'r')
    return net.readlines()

def parse_netlist(netlist):

    compline = [0,0]

    for i, line in enumerate(netlist):

        if '(components' in line:
            compline[0] = i

        if '(libparts' in line:
            compline[1] = i


    comp_lines = netlist[compline[0]:compline[1]]
    comp_lines = [line.strip(' ') for line in comp_lines]

    comp_inds = [[1,0]]
    num_comps= 0

    for i, line in enumerate(comp_lines):

        if line[0:6] == '(comp ':

            if num_comps == 0:
                num_comps += 1

            else:
                comp_inds[num_comps-1][1] = i
                num_comps += 1
                comp_inds.append([0,0])
                comp_inds[num_comps-1][0] = i

    comp_inds[-1][1] = len(comp_lines)-1

    component_sections = [comp_lines[comp[0]:comp[1]] for comp in comp_inds]

    components = dict()

    for component in component_sections:
        refdes_line = component[0]

        refdes_ind = []
        for i, char in enumerate(refdes_line):
            if char == '"':
                refdes_ind.append(i)
        
        refdes = refdes_line[refdes_ind[0]+1:refdes_ind[1]]

        components[refdes] = Component(refdes)

    netline = 0

    for i, line in enumerate(netlist):

        if '(nets' in line:
            netline = i
            break

    net_lines = netlist[netline:len(netlist)]
    net_lines = [line.strip(' ') for line in net_lines]

    net_inds = [[1,0]]
    num_nets= 0

    for i, line in enumerate(net_lines):

        if line[0:5] == '(net ':
            if num_nets == 0:
                num_nets += 1

            else:
                net_inds[num_nets-1][1] = i
                num_nets += 1
                net_inds.append([0,0])
                net_inds[num_nets-1][0] = i

    net_inds[-1][1] = len(net_lines)-1

    net_sections = [net_lines[net[0]:net[1]] for net in net_inds]

    nets = dict()
        
    for section in net_sections:

        name_ind = []
        line = section[0]

        for i in range(len(line)):
            if line[i:i+4] == 'name':
                for j, ch in enumerate(line[i:]):
                    if ch == '"':
                        name_ind.append(j+i)
    
        name = line[name_ind[0]+1:name_ind[1]] 
        net = Net(name)


        for i, line in enumerate(section[1:]):
            
            parts = line.split('(')
            parts = [parts[i].replace(')','') for i in range(len(parts))]
            parts = [parts[i].replace('"','').strip() for i in range(len(parts))]
            
            cats = {parts[i].split(' ')[0]:parts[i].split(' ')[1:] for i in range(len(parts))}
            for key in cats.keys():
                if len(cats[key]) != 0:
                    cats[key] = str(cats[key][0])

            if 'ref' not in cats.keys():
                continue

            pin = Pin()

            pin.parent = cats['ref']
            pin.num = int(cats['pin'][0])
            pin.name = cats['pinfunction'] if 'pinfunction' in cats.keys() else f'Pin_{pin.num}'
            pin.net = net
            components[pin.parent].set_pin(pin)
            net.pins.append(pin)
        
        nets[name] = net

    return nets, components



nets, cmps = parse_netlist(netlist)
# %%
