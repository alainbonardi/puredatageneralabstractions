#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pdgaBasicFunctions as bf

"""
_______________________________________________________
Generates the sa.hoa2sa#ind abstractions
_______________________________________________________
"""     
def generate_hoa2saAbstractions(dDir):
    for i in range (bf.maxAmbiOrder):
        ind = i + 1
        #opens a Pure Data file for the sa.ambi2sa#ind.pd abstraction
        fileName = dDir+'/sa.hoa2sa'+str(ind)+".pd"
        f = open(fileName, 'w')
        #
        #writes the lines of the sa.ambi2sa#ind.pd Pure Data abstraction
        #writes the objects
        bf.createMiddleCommonAbstraction(f)
        #line 0 - comment
        bf.appendXText(f, 0, 0, bf.commonComment+'sa.hoa2sa#ind.pd')
        #line 1
        in1_id = bf.appendXObj(f, 0, 1, 'inlet~')
        #in2_id = bf.appendXObj(f, 1, 1, 'inlet~')
        #line 5
        out_id = bf.appendXObj(f, 0, 5, 'outlet~')
        #line 1.5
        snake1_id = bf.appendXObj(f, 0, 1.5, 'snake~ out '+str(2*ind+1))

        #writes the ambiCarToPol on line 3
        for j in range(ind):
            k = bf.appendXObj(f, j+0.5, 3, 'sa.ambicar2pol')
        #comes back to the first one
        mult_id = snake1_id + 1
        #line 4
        snake2_id = bf.appendXObj(f, 0, 4, 'snake~ in '+str(2*ind+1))
        #writes the connections
        #connects the inlet to the snake~ out
        bf.appendXConnect(f, in1_id, 0, snake1_id, 0)
        #connects the snake~ out outlets to the ambiCarToPol modules
        #first outlet directly to snake~ in first inlet
        bf.appendXConnect(f, snake1_id, 0, snake2_id, 0)
        #next outlets to 
        for j in range(ind):
            #connections to the 2 inputs of each ambiCarToPol
            bf.appendXConnect(f, snake1_id, 1+2*j, mult_id+j, 0)
            bf.appendXConnect(f, snake1_id, 2*(j+1), mult_id+j, 1)
        #connects the ambiCarToPol outlets to the snake~ in inlets
        for j in range(ind):
            bf.appendXConnect(f, mult_id+j, 0, snake2_id, 2*j+1)
            bf.appendXConnect(f, mult_id+j, 1, snake2_id, 2*(j+1))
        #connects the snake~ in outlet to the outlet~
        bf.appendXConnect(f, snake2_id, 0, out_id, 0)
        f.close()
        
        
"""
_______________________________________________________
Generates the sa.sa2hoa#ind abstractions
_______________________________________________________
"""     
def generate_sa2hoaAbstractions(dDir):
    for i in range (bf.maxAmbiOrder):
        ind = i + 1
        #opens a Pure Data file for the sa.sa2ambi#ind.pd abstraction
        fileName = dDir+'/sa.sa2hoa'+str(ind)+".pd"
        f = open(fileName, 'w')
        #
        #writes the lines of the sa.sa2ambi#ind.pd Pure Data abstraction
        #writes the objects
        bf.createMiddleCommonAbstraction(f)
        #line 0 - comment
        bf.appendXText(f, 0, 0, bf.commonComment+'sa.sa2hoa#ind.pd')
        #line 1
        in1_id = bf.appendXObj(f, 0, 1, 'inlet~')
        #in2_id = bf.appendXObj(f, 1, 1, 'inlet~')
        #line 5
        out_id = bf.appendXObj(f, 0, 5, 'outlet~')
        #line 1.5
        snake1_id = bf.appendXObj(f, 0, 1.5, 'snake~ out '+str(2*ind+1))

        #writes the ambiPolToCar on line 3
        for j in range(ind):
            k = bf.appendXObj(f, j+0.5, 3, 'sa.ambipol2car')
        #comes back to the first one
        mult_id = snake1_id + 1
        #line 4
        snake2_id = bf.appendXObj(f, 0, 4, 'snake~ in '+str(2*ind+1))
        #writes the connections
        #connects the inlet~ to the snake~ out
        bf.appendXConnect(f, in1_id, 0, snake1_id, 0)
        #connects the snake~ out outlets to the ambiPolToCar modules
        #first outlet directly to snake~ in first inlet
        bf.appendXConnect(f, snake1_id, 0, snake2_id, 0)
        #first the other amplitudes to the inlet 0 of each ambiPolToCar
        #then the phases to the inlet 1 of each ambiPolToCar
        for j in range(ind):
            bf.appendXConnect(f, snake1_id, j+1, mult_id+j, 0)
            bf.appendXConnect(f, snake1_id, j+ind+1, mult_id+j, 1)
            #bf.appendXConnect(f, snake1_id, 2*(j+1), mult_id+j, 1)
        #connects the ambiPolToCar outlets to the snake~ in inlets
        for j in range(ind):
            bf.appendXConnect(f, mult_id+j, 0, snake2_id, 2*j+1)
            bf.appendXConnect(f, mult_id+j, 1, snake2_id, 2*(j+1))
        #connects the snake~ in outlet to the outlet~
        bf.appendXConnect(f, snake2_id, 0, out_id, 0)
        f.close()
        
        
"""
_______________________________________________________
Generates the sa.encoder#ind abstractions
_______________________________________________________
"""   
def generate_saencoders(dDir):
    for i in range (bf.maxAmbiOrder):
        ind = i + 1
        #opens a Pure Data file for the sa.encoder#ind.pd abstraction
        fileName = dDir+'/sa.encoder'+str(ind)+".pd"
        f = open(fileName, 'w')
        #writes the lines of the sa.encoder#ind.pd Pure Data abstraction
        #writes the objects
        f.write(bf.patchMiddleCanvas)
        f.write(bf.patchAbstractionCnv1_1+' sa.encoder'+str(ind)+' '+bf.patchAbstractionCnv2_1+'\n')
        bf.resetObjInd()
        f.write(bf.patchAbstractionCnv1_2+ ' spectral\ ambisonic\ encoder\ at\ order\ '+str(ind)+' '+bf.patchAbstractionCnv2_2+'\n')
        bf.incObjInd()
        f.write(bf.patchMiddleCredits)
        bf.incObjInd()
        
        #line 0.5 - loadbang
        lbng_id = bf.appendXObj(f, 2, 0.5, 'loadbang')
        #line 0.5 - sig~ 1
        sig1_id = bf.appendXObj(f, 3, 0.5, 'sig~ 1')
        #inlet~ for the phase
        in1_id = bf.appendXObj(f, 4.5, 0.5, 'inlet~')
        #line 0.75 - initial value for the phase
        float_id = bf.appendXObj(f, 2, 0.75, 'float \$1')
        #line 1 - phasesmoother abstraction
        phsmoo_id = bf.appendXObj(f, 4.5, 1.5, 'phasesmoother')
        #line 2 - *~ multipliers
        for j in range(ind):
            k = bf.appendXObj(f, 4.5+j*0.5, 2, '*~ '+str(j+1))
        #comes back to the first *~
        mult_id = phsmoo_id + 1
        #line 3 - snake~ in 
        snakein_id = bf.appendXObj(f, 3, 3, 'snake~ in '+str(2*ind+1))
        #line 4 - outlet~
        out_id = bf.appendXObj(f, 3, 4, 'outlet~')
        #adds the elements for the canvas (phase slider)
        numbox1_id = bf.appendXObj(f, 1.26, 0.68, 'else/numbox~ 6 10 100 #c0c0c4 #440008 10 0 0 0;')
        hsl1_id = bf.appendXObj(f, 0.21, 0.68, 'hsl 100 14 0 1 0 0 empty empty phase -2 -10 0 10 #fcfcfc #000000 #000000 0 1;')
        #adds 1 dblecontrol abstractions
        dblec1_id = bf.appendXObj(f, 0, 1.25, 'dblectrl')
        #adds a bang to reset to default values
        bng_id = bf.appendXObj(f, 1.7, 0.37, 'bng 16 250 50 0 empty empty empty 0 -8 0 10 #fcfcfc #000000 #000000;')
        #adds the name of the abstraction
        #title_id = bf.appendXText(f, 0.15, 0.35, 'sa.encoder'+str(ind))
    
        #writes the connections
        #hsl1 to dblec 1
        bf.appendXConnect(f, hsl1_id, 0, dblec1_id, 0)
        #inlet~ 1 to dblec 1, dblec1 to numbox1, numbox1 to encoder, encoder to snake~ out
        bf.appendXConnect(f, in1_id, 0, dblec1_id, 1)
        bf.appendXConnect(f, dblec1_id, 0, numbox1_id, 0)
        bf.appendXConnect(f, numbox1_id, 0, phsmoo_id, 0)
        #bf.appendXConnect(f, encoder_id, 0, snakeout_id, 0)
        #hsl1 to numbox1
        #bf.appendXConnect(f, hsl1_id, 0, numbox1_id, 0)
        #connects loadbang to bng
        bf.appendXConnect(f, lbng_id, 0, bng_id, 0)
        #connects the message to the hslider
        bf.appendXConnect(f, float_id, 0, hsl1_id, 0)
        #
        #connects the sig~ 1 to the first (ind+1) inlets of snake~ in
        for j in range(ind+1):
            bf.appendXConnect(f, sig1_id, 0, snakein_id, j)
        #connects the inlet~ to phasesmoother
        #bf.appendXConnect(f, in_id, 0, phsmoo_id, 0)
        #connects the outlet of phasesmoother to all the inlets of the *~~
        for j in range(ind):
            bf.appendXConnect(f, phsmoo_id, 0, mult_id+j, 0)
        #connects the outlets of the *~ to the right inlets of snake~ in
        for j in range(ind):
            bf.appendXConnect(f, mult_id+j, 0, snakein_id, ind+1+j)
        #connects the outlet of the snake~ in to the inlet of the outlet~
        bf.appendXConnect(f, snakein_id, 0, out_id, 0)
        
        #connects bang to message 0
        bf.appendXConnect(f, bng_id, 0, float_id, 0)
        #connects the right outlet of dblecntrl to the slider
        bf.appendXConnect(f, dblec1_id, 1, hsl1_id, 0)
        
        #canvas definition
        f.write('#X coords 0 -1 1 1 174 50 1 40 60;')
        
        f.close()
        
        
"""
_______________________________________________________
Generates the sa.addsource#ind abstractions
_______________________________________________________
"""   
def generate_saAddSource(dDir):
    for i in range (bf.maxAmbiOrder):
        ind = i + 1
        #opens a Pure Data file for the mc.regdecoder#ind.pd abstraction
        fileName = dDir+'/sa.addsource'+str(ind)+".pd"
        f = open(fileName, 'w')
        #writes the lines of the mc.decoderblock#ind.pd Pure Data abstraction
        #writes the objects
        f.write(bf.patchMiddleCanvas)
        f.write(bf.patchAbstractionCnv1_1+' sa.addsource'+str(ind)+' '+bf.patchAbstractionCnv2_1+'\n')
        bf.resetObjInd()
        f.write(bf.patchAbstractionCnv1_2+ ' spectral\ ambisonic\ source\ addition\ at\ order\ '+str(ind)+' '+bf.patchAbstractionCnv2_2+'\n')
        bf.incObjInd()
        f.write(bf.patchMiddleCredits)
        bf.incObjInd()
        #inlet~ 1 for the spectral ambisonic multichannel signal
        in1_id = bf.appendXObj(f, 0, 0.5, 'inlet~')
        #inlet~ 2 for the source to be added
        in2_id = bf.appendXObj(f, 1, 0.5, 'inlet~')
        #line 1 - snake~ out (2*ind+1)
        snakeout_id = bf.appendXObj(f, 0, 1, 'snake~ out '+str(2*ind+1))
        #line 2 - *~ multipliers for the amplitudes (the phases are not modified)
        for j in range(ind+1):
            k = bf.appendXObj(f, j*0.5, 2, '*~')
        #comes back to the first *~
        mult_id = snakeout_id + 1
        #line 3 - snake~ in 
        snakein_id = bf.appendXObj(f, 0, 3, 'snake~ in '+str(2*ind+1))
        #line 4 - outlet~
        out_id = bf.appendXObj(f, 0, 4, 'outlet~')
        

        #writes the connections
        #inlet~ 1 to snake~ out
        bf.appendXConnect(f, in1_id, 0, snakeout_id, 0)
        #amplitude outlets of snake~ out to the left inlets of all *~
        for j in range(ind+1):
            bf.appendXConnect(f, snakeout_id, j, mult_id+j, 0)
        #phase outlets of snake~ out to the right inlets of snake~ in
        for j in range(ind):
            bf.appendXConnect(f, snakeout_id, j+ind+1, snakein_id, j+ind+1)
        #inlet~ 2 to the right inlets of all *~
        for j in range(ind+1):
            bf.appendXConnect(f, in2_id, 0, mult_id+j, 1)
        #connects the outlets of the *~ to the left inlets of snake~ in
        for j in range(ind+1):
            bf.appendXConnect(f, mult_id+j, 0, snakein_id, j)
        #connects the outlet of the snake~ in to the inlet of the outlet~
        bf.appendXConnect(f, snakein_id, 0, out_id, 0)

        f.close()
        
"""
_______________________________________________________
Generates the sa.map#ind abstractions
_______________________________________________________
"""   
def generate_samap(dDir):
    for i in range (bf.maxAmbiOrder):
        ind = i + 1
        #opens a Pure Data file for the sa.map#ind.pd abstractions
        fileName = dDir+'/sa.map'+str(ind)+".pd"
        f = open(fileName, 'w')
        #writes the lines of the sa.map#ind.pd Pure Data abstraction
        #writes the objects
        f.write(bf.patchMiddleCanvas)
        f.write(bf.patchAbstractionCnv1_1+' sa.map'+str(ind)+' '+bf.patchAbstractionCnv2_1+'\n')
        bf.resetObjInd()
        f.write(bf.patchAbstractionCnv1_2+ ' sa\ map\ at\ order\ '+str(ind)+' '+bf.patchAbstractionCnv2_2+'\n')
        bf.incObjInd()

        #line 0.5 - loadbang
        lbng_id = bf.appendXObj(f, 2, 0.5, 'loadbang')
        #line 0.5 - inlet~ 1 for phase
        in1_id = bf.appendXObj(f, 3, 0.5, 'inlet~')
        #line 0.5 - inlet~ 2 for distance
        in2_id = bf.appendXObj(f, 4, 0.5, 'inlet~')
        #line 0.75 - float $1 and float $2 initial values
        float1_id = bf.appendXObj(f, 2, 0.75, 'float \$1')
        float2_id = bf.appendXObj(f, 2.5, 0.75, 'float \$2')
        #line 1 - sa.encoder(2*ind+1) 
        encoder_id = bf.appendXObj(f, 2.5, 1, 'sa.encoder'+str(ind))
        #line 1 - snapshot10line
        snap_id = bf.appendXObj(f, 4, 1, 'snapshot10line')
        #line 1.5 - snake~ out
        snakeout_id = bf.appendXObj(f, 3, 2, 'snake~ out '+str(2*ind+1))
        #line 1.5 - list of mapweight
        for j in range(ind+1):
            k = bf.appendXObj(f, 4+j, 1.5, 'mapweight '+str(ind)+' '+str(j))
        #comes back to the beginning
        mapweight_id = snakeout_id + 1
        #line 2 - sig~ objects under the mapweight abstractions
        for j in range(ind+1):
            k = bf.appendXObj(f, 4+j, 2, 'sig~')
        #comes back to the first one
        sig_id = mapweight_id + ind + 1
        #line 3 - snake~ in
        snakein_id = bf.appendXObj(f, 4, 3, 'snake~ in '+str(2*ind+1)+' -------')
        #line 5 - outlet~
        out_id = bf.appendXObj(f, 4, 5, 'outlet~')
        #
        #adds an interface (inside a canvas defined below => X coords)
        numbox1_id = bf.appendXObj(f, 1.26, 0.68, 'numbox~ 6 10 100 #c0c0c4 #440008 10 0 0 0;')
        numbox2_id = bf.appendXObj(f, 1.26, 0.98, 'numbox~ 6 10 100 #c0c0c4 #440008 10 0 0 0;')
        hsl1_id = bf.appendXObj(f, 0.21, 0.68, 'hsl 100 14 0 1 0 0 empty empty phase -2 -10 0 10 #fcfcfc #000000 #000000 0 1;')
        hsl2_id = bf.appendXObj(f, 0.21, 0.98, 'hsl 100 14 0 5 0 0 empty empty distance -2 -10 0 10 #fcfcfc #000000 #000000 0 1;')  
        #adds 2 dblecontrol abstractions
        dblec1_id = bf.appendXObj(f, 0, 1.25, 'dblectrl')
        dblec2_id = bf.appendXObj(f, 1, 1.25, 'dblectrl')
        #adds a bang to reset to default values
        bng_id = bf.appendXObj(f, 1.7, 0.37, 'bng 16 250 50 0 empty empty empty 0 -8 0 10 #fcfcfc #000000 #000000;')
        #adds the name of the abstraction
        #title_id = bf.appendXText(f, 0.15, 0.35, 'sa.map'+str(ind))
        #
        f.write(bf.patchMiddleCredits)
        bf.incObjInd()
        
        #connections
        #hsl1 to dblec 1
        bf.appendXConnect(f, hsl1_id, 0, dblec1_id, 0)
        #hsl2 to dblec 2
        bf.appendXConnect(f, hsl2_id, 0, dblec2_id, 0)
        #inlet~ 1 to dblec 1, dblec1 to numbox1, numbox1 to encoder, encoder to snake~ out
        bf.appendXConnect(f, in1_id, 0, dblec1_id, 1)
        bf.appendXConnect(f, dblec1_id, 0, numbox1_id, 0)
        bf.appendXConnect(f, numbox1_id, 0, encoder_id, 0)
        bf.appendXConnect(f, encoder_id, 0, snakeout_id, 0)   
        #inlet~ 2 to dblec 2, dblec2 to numbox2, numbox2 to snapshot10line
        bf.appendXConnect(f, in2_id, 0, dblec2_id, 1)
        bf.appendXConnect(f, dblec2_id, 0, numbox2_id, 0)
        bf.appendXConnect(f, numbox2_id, 0, snap_id, 0)
        #bf.appendXConnect(f, encoder_id, 0, snakeout_id, 0)  
        #connects loadbang to bng
        bf.appendXConnect(f, lbng_id, 0, bng_id, 0)
        #connects the messages to the hsliders
        bf.appendXConnect(f, float1_id, 0, hsl1_id, 0)
        bf.appendXConnect(f, float2_id, 0, hsl2_id, 0)
        #connects bang to messages 0 and 1
        bf.appendXConnect(f, bng_id, 0, float1_id, 0)
        bf.appendXConnect(f, bng_id, 0, float2_id, 0)
        #
        #snapshot10line to all mapweight abstractions
        for j in range(ind+1):
            bf.appendXConnect(f, snap_id, 0, mapweight_id+j, 0)
        #all mapweight abstractions to sig~~
        for j in range(ind+1):
            bf.appendXConnect(f, mapweight_id+j, 0, sig_id+j, 0)
        #all sig~ to the left inlets of snake~ in
        for j in range(ind+1):
            bf.appendXConnect(f, sig_id+j, 0, snakein_id, j)
        #the phase outlets of the encoder are connected to the right inlets of snake~ in
        for j in range(ind):
            bf.appendXConnect(f, snakeout_id, j+ind+1, snakein_id, j+ind+1)
        #snake~ in to outlet~~
        bf.appendXConnect(f, snakein_id, 0, out_id, 0)
        #hsl1 to numbox1
        #bf.appendXConnect(f, hsl1_id, 0, numbox1_id, 0)
        #hsl2 to numbox2
        #bf.appendXConnect(f, hsl2_id, 0, numbox2_id, 0)
        #connects the right outlet of dblecntrls to the sliders
        bf.appendXConnect(f, dblec1_id, 1, hsl1_id, 0)
        bf.appendXConnect(f, dblec2_id, 1, hsl2_id, 0)

        #canvas definition
        f.write('#X coords 0 -1 1 1 174 80 1 40 60;')

        
        f.close()
        
        
"""
_______________________________________________________
Generates the sa.widen#ind abstractions
_______________________________________________________
"""   
def generate_sawiden(dDir):
    for i in range (bf.maxAmbiOrder):
        ind = i + 1
        #opens a Pure Data file for the sa.widen#ind.pd abstractions
        fileName = dDir+'/sa.widen'+str(ind)+".pd"
        f = open(fileName, 'w')
        #writes the lines of the sa.widen#ind.pd Pure Data abstraction
        #writes the objects
        f.write(bf.patchMiddleCanvas)
        f.write(bf.patchAbstractionCnv1_1+' sa.widen'+str(ind)+' '+bf.patchAbstractionCnv2_1+'\n')
        bf.resetObjInd()
        f.write(bf.patchAbstractionCnv1_2+ ' sa\ widen\ at\ order\ '+str(ind)+' '+bf.patchAbstractionCnv2_2+'\n')
        bf.incObjInd()

        #line 0.5 - loadbang
        lbng_id = bf.appendXObj(f, 2, 0.5, 'loadbang')
        #line 0.5 - inlet 1 for ambisonic signal
        in1_id = bf.appendXObj(f, 3, 0.5, 'inlet~')
        #line 0.5 - inlet~ 2 for w
        in2_id = bf.appendXObj(f, 5, 0.5, 'inlet~')
        #line 0.75 - initial w value in float $1
        float1_id = bf.appendXObj(f, 2, 0.75, 'float \$1')
        #line 1 - snapshot10line
        snap_id = bf.appendXObj(f, 5, 1, 'snapshot10line')
        #line 1.5 - snake~ out
        snakeout_id = bf.appendXObj(f, 3, 1.5, 'snake~ out '+str(2*ind+1))
        #line 1.5 - list of mapweight
        for j in range(ind+1):
            k = bf.appendXObj(f, 5+j, 1.5, 'widenweight '+str(ind)+' '+str(j))
        #comes back to the beginning
        widenweight_id = snakeout_id + 1
        #line 2 - *~ objects under the mapweight abstractions
        for j in range(ind+1):
            k = bf.appendXObj(f, 3+j, 2.5, '*~')
        #comes back to the first one
        mult_id = widenweight_id + ind + 1
        #line 3 - snake~ in
        snakein_id = bf.appendXObj(f, 3, 3, 'snake~ in '+str(2*ind+1)+' -------')
        #line 5 - outlet~
        out_id = bf.appendXObj(f, 3, 5, 'outlet~')
        #adds the elements for the canvas (w slider)
        numbox1_id = bf.appendXObj(f, 1.26, 0.68, 'else/numbox~ 6 10 100 #c0c0c4 #440008 10 0 0 0;')
        hsl1_id = bf.appendXObj(f, 0.21, 0.68, 'hsl 100 14 0 1 0 0 empty empty w -2 -10 0 10 #fcfcfc #000000 #000000 0 1;')
        #adds 1 dblecontrol abstractions
        dblec1_id = bf.appendXObj(f, 0, 1.25, 'dblectrl')
        #adds a bang to reset to default values
        bng_id = bf.appendXObj(f, 1.7, 0.37, 'bng 16 250 50 0 empty empty empty 0 -8 0 10 #fcfcfc #000000 #000000;')
        #adds the name of the abstraction
        #title_id = bf.appendXText(f, 0.15, 0.35, 'sa.widen'+str(ind))
        
        f.write(bf.patchMiddleCredits)
        bf.incObjInd()
        
        #connections
        #hsl1 to dblec 1
        bf.appendXConnect(f, hsl1_id, 0, dblec1_id, 0)
        #inlet~ 1 to dblec 1, dblec1 to numbox1, numbox1 to encoder, encoder to snake~ out
        bf.appendXConnect(f, in2_id, 0, dblec1_id, 1)
        bf.appendXConnect(f, dblec1_id, 0, numbox1_id, 0)
        bf.appendXConnect(f, numbox1_id, 0, snap_id, 0)
        #bf.appendXConnect(f, encoder_id, 0, snakeout_id, 0)
        #hsl1 to numbox1
        #bf.appendXConnect(f, hsl1_id, 0, numbox1_id, 0)
        #connects loadbang to bng
        bf.appendXConnect(f, lbng_id, 0, bng_id, 0)
        #connects the message to the hslider
        bf.appendXConnect(f, float1_id, 0, hsl1_id, 0)
        #connects the bang to the message 0
        bf.appendXConnect(f, bng_id, 0, float1_id, 0)
        #the right outlet of dblec1 to the inlet of the slider
        bf.appendXConnect(f, dblec1_id, 1, hsl1_id, 0)
        #inlet~ 1 to snake~ out if it is a map
        bf.appendXConnect(f, in1_id, 0, snakeout_id, 0)       
        #inlet~ 2 to snapshot10line
        bf.appendXConnect(f, in2_id, 0, snap_id, 0)
        #snapshot10line to all widenweight abstractions
        for j in range(ind+1):
            bf.appendXConnect(f, snap_id, 0, widenweight_id+j, 0)
        #all widenweight abstractions to the right inlets of *~
        for j in range(ind+1):
            bf.appendXConnect(f, widenweight_id+j, 0, mult_id+j, 1)
        #all *~ to the left inlets of snake~ in
        for j in range(ind+1):
            bf.appendXConnect(f, mult_id+j, 0, snakein_id, j)
        #the amplitude outlets of the incoming sa situation are connected to the left inlets of *~~
        for j in range(ind+1):
            bf.appendXConnect(f, snakeout_id, j, mult_id+j, 0)
        #the phase outlets of the incoming sa situation are connected to the right inlets of snake~ in
        for j in range(ind):
            bf.appendXConnect(f, snakeout_id, j+ind+1, snakein_id, j+ind+1)
        #snake~ in to outlet~~
        bf.appendXConnect(f, snakein_id, 0, out_id, 0)
        
        #canvas definition
        f.write('#X coords 0 -1 1 1 174 50 1 40 60;')
        
        f.close()
        

"""
_______________________________________________________
Generates the sa.fmmod#ind abstractions
_______________________________________________________
"""   
def generate_safmmod(dDir):
    for i in range (bf.maxAmbiOrder):
        ind = i + 1
        #opens a Pure Data file for the sa.fmmod#ind.pd abstractions
        fileName = dDir+'/sa.fmmod'+str(ind)+".pd"
        f = open(fileName, 'w')
        #writes the lines of the sa.fmphases#ind.pd Pure Data abstraction
        #writes the objects
        f.write(bf.patchMiddleCanvas)
        f.write(bf.patchAbstractionCnv1_1+' sa.fmmod'+str(ind)+' '+bf.patchAbstractionCnv2_1+'\n')
        bf.resetObjInd()
        f.write(bf.patchAbstractionCnv1_2+ ' sa\ fm\ modulation\ of\ phases\ at\ order\ '+str(ind)+' '+bf.patchAbstractionCnv2_2+'\n')
        bf.incObjInd()

        #line 0.5 - loadbang
        lbng_id = bf.appendXObj(f, 2, 0.5, 'loadbang')
        #line 0.5 - inlet~ 0
        in0_id = bf.appendXObj(f, 3, 0.5, 'inlet~')
        #line 0.5 - inlet~ 1 for depth
        in1_id = bf.appendXObj(f, 4, 0.5, 'inlet~')
        #line 0.5 - inlet~ 2 for rate
        in2_id = bf.appendXObj(f, 5, 0.5, 'inlet~')
        #line 0.75 - initial values with float $1 and float $2
        float1_id = bf.appendXObj(f, 2, 0.75, 'float \$1')
        float2_id = bf.appendXObj(f, 2.5, 0.75, 'float \$2')
        #line 1 - sa.encoder(2*ind+1) 
        #encoder_id = bf.appendXObj(f, 2.5, 1, 'sa.encoder'+str(ind))
        #line 1 - phasor~~
        phasor_id = bf.appendXObj(f, 4, 1, 'phasor~')
        #line 1 - phasesmoother 2
        phasesmoother2_id = bf.appendXObj(f, 5, 1, 'phasesmoother')
        #line 1.5 - snapshot10line
        phasesmoother1_id = bf.appendXObj(f, 4, 1.5, 'phasesmoother')
        #line 1.5 - snake~ out
        snakeout_id = bf.appendXObj(f, 3, 2, 'snake~ out '+str(2*ind+1))
        #line 1.5 - list of mapweight
        for j in range(ind):
            k = bf.appendXObj(f, 4+j, 2, 'cosfm '+str(j)+' '+str(ind))
        #comes back to the beginning
        cosfm_id = snakeout_id + 1
        #line 2 - +~ objects under the cosfm abstractions
        for j in range(ind):
            k = bf.appendXObj(f, 4+j, 3, '+~')
        #comes back to the first one
        plus_id = cosfm_id + ind
        #line 3 - snake~ in
        snakein_id = bf.appendXObj(f, 3, 4, 'snake~ in '+str(2*ind+1)+' -------')
        #line 5 - outlet~
        out_id = bf.appendXObj(f, 3, 5, 'outlet~')
        #
        #adds an interface (inside a canvas defined below => X coords)
        numbox1_id = bf.appendXObj(f, 1.26, 0.68, 'else/numbox~ 6 10 100 #c0c0c4 #440008 10 0 0 0;')
        numbox2_id = bf.appendXObj(f, 1.26, 0.98, 'else/numbox~ 6 10 100 #c0c0c4 #440008 10 0 0 0;')
        hsl1_id = bf.appendXObj(f, 0.21, 0.68, 'hsl 100 14 0 1 0 0 empty empty depth -2 -10 0 10 #fcfcfc #000000 #000000 0 1;')
        hsl2_id = bf.appendXObj(f, 0.21, 0.98, 'hsl 100 14 0 5 0 0 empty empty rate -2 -10 0 10 #fcfcfc #000000 #000000 0 1;')  
        #adds 2 dblecontrol abstractions
        dblec1_id = bf.appendXObj(f, 0, 1.25, 'dblectrl')
        dblec2_id = bf.appendXObj(f, 1, 1.25, 'dblectrl')
        #adds a bang to reset to default values
        bng_id = bf.appendXObj(f, 1.7, 0.37, 'bng 16 250 50 0 empty empty empty 0 -8 0 10 #fcfcfc #000000 #000000;')
        #adds the name of the abstraction
        #title_id = bf.appendXText(f, 0.15, 0.35, 'sa.fmphases'+str(ind))
        #
        f.write(bf.patchMiddleCredits)
        bf.incObjInd()
        
        #connections
        #hsl1 to dblec 1
        bf.appendXConnect(f, hsl1_id, 0, dblec1_id, 0)
        #hsl2 to dblec 2
        bf.appendXConnect(f, hsl2_id, 0, dblec2_id, 0)
        #inlet~ 1 to dblec 1, dblec1 to numbox1, numbox1 to encoder, encoder to snake~ out
        bf.appendXConnect(f, in1_id, 0, dblec1_id, 1)
        bf.appendXConnect(f, dblec1_id, 0, numbox1_id, 0)
        #bf.appendXConnect(f, numbox1_id, 0, encoder_id, 0)
        bf.appendXConnect(f, in0_id, 0, snakeout_id, 0)   
        #inlet~ 2 to dblec 2, dblec2 to numbox2, numbox2 to snapshot10line
        bf.appendXConnect(f, in2_id, 0, phasesmoother2_id, 0)
        bf.appendXConnect(f, phasesmoother2_id, 0, dblec2_id, 1)
        bf.appendXConnect(f, dblec2_id, 0, numbox2_id, 0)
        bf.appendXConnect(f, numbox2_id, 0, phasor_id, 0)
        bf.appendXConnect(f, phasor_id, 0, phasesmoother1_id, 0)
        #bf.appendXConnect(f, encoder_id, 0, snakeout_id, 0)  
        #connects loadbang to bng
        bf.appendXConnect(f, lbng_id, 0, bng_id, 0)
        #connects the floats to the hsliders
        bf.appendXConnect(f, float1_id, 0, hsl1_id, 0)
        bf.appendXConnect(f, float2_id, 0, hsl2_id, 0)
        #connects bang to floats
        bf.appendXConnect(f, bng_id, 0, float1_id, 0)
        bf.appendXConnect(f, bng_id, 0, float2_id, 0)
        #bf.appendXConnect(f, bng_id, 0, msg1_id, 0)
        #
        #right inlets of snake~ out to left inlets of +~~
        for j in range(ind):
            bf.appendXConnect(f, snakeout_id, ind+j+1, plus_id+j, 0)
        #numbox~1 to all cosfm left inlets
        for j in range(ind):
            bf.appendXConnect(f, numbox1_id, 0, cosfm_id+j, 0)
        #phasesmoother to all cosfm abstractions
        for j in range(ind):
            bf.appendXConnect(f, phasesmoother1_id, 0, cosfm_id+j, 1)
        #all cosfm abstractions to sig+
        for j in range(ind):
            bf.appendXConnect(f, cosfm_id+j, 0, plus_id+j, 1)
        #all +~ to the right inlets of snake~ in
        for j in range(ind):
            bf.appendXConnect(f, plus_id+j, 0, snakein_id, j+ind+1)
        #the phase outlets of the encoder are connected to the right inlets of snake~ in
        for j in range(ind+1):
            bf.appendXConnect(f, snakeout_id, j, snakein_id, j)
        #snake~ in to outlet~~
        bf.appendXConnect(f, snakein_id, 0, out_id, 0)
        #hsl1 to numbox1
        #bf.appendXConnect(f, hsl1_id, 0, numbox1_id, 0)
        #hsl2 to numbox2
        #bf.appendXConnect(f, hsl2_id, 0, numbox2_id, 0)
        #connects the right outlet of dblecntrls to the sliders
        bf.appendXConnect(f, dblec1_id, 1, hsl1_id, 0)
        bf.appendXConnect(f, dblec2_id, 1, hsl2_id, 0)

        #canvas definition
        f.write('#X coords 0 -1 1 1 174 80 1 40 60;')

        
        f.close()
        
        
"""
_______________________________________________________
Generates the sa.murailmod#ind abstractions
_______________________________________________________
"""   
def generate_samurailmod(dDir):
    for i in range (bf.maxAmbiOrder):
        ind = i + 1
        #opens a Pure Data file for the sa.murailmod#ind.pd abstractions
        fileName = dDir+'/sa.murailmod'+str(ind)+".pd"
        f = open(fileName, 'w')
        #writes the lines of the sa.fmphases#ind.pd Pure Data abstraction
        #writes the objects
        f.write(bf.patchMiddleCanvas)
        f.write(bf.patchAbstractionCnv1_1+' sa.murailmod'+str(ind)+' '+bf.patchAbstractionCnv2_1+'\n')
        bf.resetObjInd()
        f.write(bf.patchAbstractionCnv1_2+ ' sa\ Murail-based\ modulation\ of\ phases\ at\ order\ '+str(ind)+' '+bf.patchAbstractionCnv2_2+'\n')
        bf.incObjInd()

        #line 0.5 - loadbang
        lbng_id = bf.appendXObj(f, 2, 0.5, 'loadbang')
        #line 0.5 - inlet~ 0
        in0_id = bf.appendXObj(f, 3, 0.5, 'inlet~')
        #line 0.5 - inlet~ 1 for depth
        in1_id = bf.appendXObj(f, 4, 0.5, 'inlet~')
        #line 0.5 - inlet~ 2 for rate
        in2_id = bf.appendXObj(f, 5, 0.5, 'inlet~')
        #line 0.75 - initial values with float $1 and float $2
        float1_id = bf.appendXObj(f, 2, 0.75, 'float \$1')
        float2_id = bf.appendXObj(f, 2.5, 0.75, 'float \$2')
        #line 1 - sa.encoder(2*ind+1) 
        #encoder_id = bf.appendXObj(f, 2.5, 1, 'sa.encoder'+str(ind))
        #line 1 - phasor~~
        phasor_id = bf.appendXObj(f, 4, 1, 'phasor~')
        #line 1 - phasesmoother 2
        phasesmoother2_id = bf.appendXObj(f, 5, 1, 'phasesmoother')
        #line 1.5 - snapshot10line
        phasesmoother1_id = bf.appendXObj(f, 4, 1.5, 'phasesmoother')
        #line 1.5 - snake~ out
        snakeout_id = bf.appendXObj(f, 3, 2, 'snake~ out '+str(2*ind+1))
        #line 1.5 - list of mapweight
        for j in range(ind):
            k = bf.appendXObj(f, 4+j, 2, 'murailmod '+str(j+1))
        #comes back to the beginning
        murailmod_id = snakeout_id + 1
        #line 2 - +~ objects under the cosfm abstractions
        for j in range(ind):
            k = bf.appendXObj(f, 4+j, 3, '+~')
        #comes back to the first one
        plus_id = murailmod_id + ind
        #line 3 - snake~ in
        snakein_id = bf.appendXObj(f, 3, 4, 'snake~ in '+str(2*ind+1)+' -------')
        #line 5 - outlet~
        out_id = bf.appendXObj(f, 3, 5, 'outlet~')
        #
        #adds an interface (inside a canvas defined below => X coords)
        numbox1_id = bf.appendXObj(f, 1.26, 0.68, 'else/numbox~ 6 10 100 #c0c0c4 #440008 10 0 0 0;')
        numbox2_id = bf.appendXObj(f, 1.26, 0.98, 'else/numbox~ 6 10 100 #c0c0c4 #440008 10 0 0 0;')
        hsl1_id = bf.appendXObj(f, 0.21, 0.68, 'hsl 100 14 0 1 0 0 empty empty depth -2 -10 0 10 #fcfcfc #000000 #000000 0 1;')
        hsl2_id = bf.appendXObj(f, 0.21, 0.98, 'hsl 100 14 0 5 0 0 empty empty rate -2 -10 0 10 #fcfcfc #000000 #000000 0 1;')  
        #adds 2 dblecontrol abstractions
        dblec1_id = bf.appendXObj(f, 0, 1.25, 'dblectrl')
        dblec2_id = bf.appendXObj(f, 1, 1.25, 'dblectrl')
        #adds a bang to reset to default values
        bng_id = bf.appendXObj(f, 1.7, 0.37, 'bng 16 250 50 0 empty empty empty 0 -8 0 10 #fcfcfc #000000 #000000;')
        #adds the name of the abstraction
        #title_id = bf.appendXText(f, 0.15, 0.35, 'sa.fmphases'+str(ind))
        #
        f.write(bf.patchMiddleCredits)
        bf.incObjInd()
        
        #connections
        #hsl1 to dblec 1
        bf.appendXConnect(f, hsl1_id, 0, dblec1_id, 0)
        #hsl2 to dblec 2
        bf.appendXConnect(f, hsl2_id, 0, dblec2_id, 0)
        #inlet~ 1 to dblec 1, dblec1 to numbox1, numbox1 to encoder, encoder to snake~ out
        bf.appendXConnect(f, in1_id, 0, dblec1_id, 1)
        bf.appendXConnect(f, dblec1_id, 0, numbox1_id, 0)
        #bf.appendXConnect(f, numbox1_id, 0, encoder_id, 0)
        bf.appendXConnect(f, in0_id, 0, snakeout_id, 0)   
        #inlet~ 2 to dblec 2, dblec2 to numbox2, numbox2 to snapshot10line
        bf.appendXConnect(f, in2_id, 0, phasesmoother2_id, 0)
        bf.appendXConnect(f, phasesmoother2_id, 0, dblec2_id, 1)
        bf.appendXConnect(f, dblec2_id, 0, numbox2_id, 0)
        bf.appendXConnect(f, numbox2_id, 0, phasor_id, 0)
        bf.appendXConnect(f, phasor_id, 0, phasesmoother1_id, 0)
        #bf.appendXConnect(f, encoder_id, 0, snakeout_id, 0)  
        #connects loadbang to bng
        bf.appendXConnect(f, lbng_id, 0, bng_id, 0)
        #connects the floats to the hsliders
        bf.appendXConnect(f, float1_id, 0, hsl1_id, 0)
        bf.appendXConnect(f, float2_id, 0, hsl2_id, 0)
        #connects bang to floats
        bf.appendXConnect(f, bng_id, 0, float1_id, 0)
        bf.appendXConnect(f, bng_id, 0, float2_id, 0)
        #bf.appendXConnect(f, bng_id, 0, msg1_id, 0)
        #
        #right inlets of snake~ out to left inlets of +~~
        for j in range(ind):
            bf.appendXConnect(f, snakeout_id, ind+j+1, plus_id+j, 0)
        #numbox~1 to all cosfm left inlets
        for j in range(ind):
            bf.appendXConnect(f, numbox1_id, 0, murailmod_id+j, 0)
        #phasesmoother to all cosfm abstractions
        for j in range(ind):
            bf.appendXConnect(f, phasesmoother1_id, 0, murailmod_id+j, 1)
        #all cosfm abstractions to sig+
        for j in range(ind):
            bf.appendXConnect(f, murailmod_id+j, 0, plus_id+j, 1)
        #all +~ to the right inlets of snake~ in
        for j in range(ind):
            bf.appendXConnect(f, plus_id+j, 0, snakein_id, j+ind+1)
        #the phase outlets of the encoder are connected to the right inlets of snake~ in
        for j in range(ind+1):
            bf.appendXConnect(f, snakeout_id, j, snakein_id, j)
        #snake~ in to outlet~~
        bf.appendXConnect(f, snakein_id, 0, out_id, 0)
        #hsl1 to numbox1
        #bf.appendXConnect(f, hsl1_id, 0, numbox1_id, 0)
        #hsl2 to numbox2
        #bf.appendXConnect(f, hsl2_id, 0, numbox2_id, 0)
        #connects the right outlet of dblecntrls to the sliders
        bf.appendXConnect(f, dblec1_id, 1, hsl1_id, 0)
        bf.appendXConnect(f, dblec2_id, 1, hsl2_id, 0)

        #canvas definition
        f.write('#X coords 0 -1 1 1 174 80 1 40 60;')

        
        f.close()
        
        
"""
_______________________________________________________
Generates the sa.granu#ind abstractions
_______________________________________________________
"""   
def generate_sagranu(dDir):
    for i in range (bf.maxAmbiOrder):
        ind = i + 1
        #opens a Pure Data file for the sa.granu#ind.pd abstractions
        fileName = dDir+'/sa.granu'+str(ind)+".pd"
        f = open(fileName, 'w')
        #writes the lines of the sa.granu#ind.pd Pure Data abstraction
        #writes the objects
        f.write(bf.patchMiddleCanvas)
        f.write(bf.patchAbstractionCnv1_1+' sa.granu'+str(ind)+' '+bf.patchAbstractionCnv2_1+'\n')
        bf.resetObjInd()
        f.write(bf.patchAbstractionCnv1_2+ ' sa\ granulator\ on\ phases\ at\ order\ '+str(ind)+' '+bf.patchAbstractionCnv2_2+'\n')
        bf.incObjInd()

        #line 0.5 - loadbang
        lbng_id = bf.appendXObj(f, 2, 0.5, 'loadbang')
        #line 0.5 - inlet~ 0 for spectral ambisonic signal
        in0_id = bf.appendXObj(f, 3, 0.5, 'inlet~')
        #line 0.5 - inlet~ 1 for duration (msec)
        in1_id = bf.appendXObj(f, 4, 0.5, 'inlet~')
        #line 0.5 - inlet~ 2 for random duration (0 - 1)
        in2_id = bf.appendXObj(f, 5, 0.5, 'inlet~')
        #line 0.5 - inlet~ 3 for open (0 - 1)
        in3_id = bf.appendXObj(f, 6, 0.5, 'inlet~')
        #line 0.75 - initial values with float $1, float $2 and float $3
        float1_id = bf.appendXObj(f, 2, 0.75, 'float \$1')
        float2_id = bf.appendXObj(f, 2.5, 0.75, 'float \$2')
        float3_id = bf.appendXObj(f, 3, 0.75, 'float \$3')
        #line 1.5 - snake~ out
        snakeout_id = bf.appendXObj(f, 3, 2, 'snake~ out '+str(2*ind+1))
        #line 1.5 - list of aleaPhase abstractions
        for j in range(ind):
            k = bf.appendXObj(f, 4+j, 2, 'aleaPhase')
        #comes back to the beginning
        aleaphase_id = snakeout_id + 1
        #line 2 - +~ objects under the aleaPhase abstractions
        for j in range(ind):
            k = bf.appendXObj(f, 4+j, 3, '+~')
        #comes back to the first one
        plus_id = aleaphase_id + ind
        #line 3 - snake~ in
        snakein_id = bf.appendXObj(f, 3, 4, 'snake~ in '+str(2*ind+1)+' -------')
        #line 5 - outlet~
        out_id = bf.appendXObj(f, 3, 5, 'outlet~')
        #
        #adds an interface (inside a canvas defined below => X coords)
        numbox1_id = bf.appendXObj(f, 1.26, 0.68, 'else/numbox~ 6 10 100 #c0c0c4 #440008 10 0 0 0;')
        numbox2_id = bf.appendXObj(f, 1.26, 0.98, 'else/numbox~ 6 10 100 #c0c0c4 #440008 10 0 0 0;')
        numbox3_id = bf.appendXObj(f, 1.26, 1.28, 'else/numbox~ 6 10 100 #c0c0c4 #440008 10 0 0 0;')
        hsl1_id = bf.appendXObj(f, 0.21, 0.68, 'hsl 100 14 0 5000 0 0 empty empty duration -2 -10 0 10 ##dfdfdf #000000 #000000 0 1;')
        hsl2_id = bf.appendXObj(f, 0.21, 0.98, 'hsl 100 14 0 1 0 0 empty empty rnd_dur -2 -10 0 10 ##dfdfdf #000000 #000000 0 1;')  
        hsl3_id = bf.appendXObj(f, 0.21, 1.28, 'hsl 100 14 0 1 0 0 empty empty open -2 -10 0 10 ##dfdfdf #000000 #000000 0 1;')  
        #adds 3 dblecontrol abstractions
        dblec1_id = bf.appendXObj(f, 0, 2.5, 'dblectrl')
        dblec2_id = bf.appendXObj(f, 1, 2.5, 'dblectrl')
        dblec3_id = bf.appendXObj(f, 2, 2.5, 'dblectrl')
        #adds a bang to reset to default values
        bng_id = bf.appendXObj(f, 1.7, 0.37, 'bng 16 250 50 0 empty empty empty 0 -8 0 10 #fcfcfc #000000 #000000;')
        #adds the name of the abstraction
        #title_id = bf.appendXText(f, 0.15, 0.35, 'sa.fmphases'+str(ind))
        #
        f.write(bf.patchMiddleCredits)
        bf.incObjInd()
        
        #connections
        #hsl1 to dblec 1
        bf.appendXConnect(f, hsl1_id, 0, dblec1_id, 0)
        #hsl2 to dblec 2
        bf.appendXConnect(f, hsl2_id, 0, dblec2_id, 0)
        #hsl3 to dblec 3
        bf.appendXConnect(f, hsl3_id, 0, dblec3_id, 0)
        #inlet~ 1 to dblec 1, dblec1 to numbox1, numbox1 to the first inlet of aleaPhase abstractions
        bf.appendXConnect(f, in1_id, 0, dblec1_id, 1)
        bf.appendXConnect(f, dblec1_id, 0, numbox1_id, 0)
        for j in range(ind):
            bf.appendXConnect(f, numbox1_id, 0, aleaphase_id+j, 0)
        #
        #inlet~ 2 to dblec 2, dblec2 to numbox2, numbox2 to the second inlet of aleaPhase abstractions
        bf.appendXConnect(f, in2_id, 0, dblec2_id, 1)
        bf.appendXConnect(f, dblec2_id, 0, numbox2_id, 0)
        for j in range(ind):
            bf.appendXConnect(f, numbox2_id, 0, aleaphase_id+j, 1)
        #
        #inlet~ 3 to dblec 3, dblec3 to numbox3, numbox3 to the third inlet of aleaPhase abstractions
        bf.appendXConnect(f, in3_id, 0, dblec3_id, 1)
        bf.appendXConnect(f, dblec3_id, 0, numbox3_id, 0)
        for j in range(ind):
            bf.appendXConnect(f, numbox3_id, 0, aleaphase_id+j, 2)
        
        bf.appendXConnect(f, in0_id, 0, snakeout_id, 0)   
        #connects loadbang to bng
        bf.appendXConnect(f, lbng_id, 0, bng_id, 0)
        #connects the floats to the hsliders
        bf.appendXConnect(f, float1_id, 0, hsl1_id, 0)
        bf.appendXConnect(f, float2_id, 0, hsl2_id, 0)
        bf.appendXConnect(f, float3_id, 0, hsl3_id, 0)
        #connects bang to floats
        bf.appendXConnect(f, bng_id, 0, float1_id, 0)
        bf.appendXConnect(f, bng_id, 0, float2_id, 0)
        bf.appendXConnect(f, bng_id, 0, float3_id, 0)        
        #
        #right inlets of snake~ out to left inlets of +~~
        for j in range(ind):
            bf.appendXConnect(f, snakeout_id, ind+j+1, plus_id+j, 0)
        #all aleaPhases outlets to the right inlets of all +~~
        for j in range(ind):
            bf.appendXConnect(f, aleaphase_id+j, 0, plus_id+j, 1)
        #all +~ to the right inlets of snake~ in
        for j in range(ind):
            bf.appendXConnect(f, plus_id+j, 0, snakein_id, j+ind+1)
        #the phase outlets of the encoder are connected to the right inlets of snake~ in
        for j in range(ind+1):
            bf.appendXConnect(f, snakeout_id, j, snakein_id, j)
        #snake~ in to outlet~~
        bf.appendXConnect(f, snakein_id, 0, out_id, 0)
        #hsl1 to numbox1
        #bf.appendXConnect(f, hsl1_id, 0, numbox1_id, 0)
        #hsl2 to numbox2
        #bf.appendXConnect(f, hsl2_id, 0, numbox2_id, 0)
        #connects the right outlet of dblecntrls to the sliders
        bf.appendXConnect(f, dblec1_id, 1, hsl1_id, 0)
        bf.appendXConnect(f, dblec2_id, 1, hsl2_id, 0)
        bf.appendXConnect(f, dblec3_id, 1, hsl3_id, 0)

        #canvas definition
        f.write('#X coords 0 -1 1 1 174 110 1 40 60;')

        
        f.close()
        
        
        
"""
_______________________________________________________
Generates the sa.gain#ind abstractions
_______________________________________________________
"""   
def generate_sagain(dDir):
    for i in range (bf.maxAmbiOrder):
        ind = i + 1
        #opens a Pure Data file for the sa.gain#ind.pd abstraction
        fileName = dDir+'/sa.gain'+str(ind)+".pd"
        f = open(fileName, 'w')
        #writes the lines of the sa.gain#ind.pd Pure Data abstraction
        #writes the objects
        f.write(bf.patchMiddleCanvas)
        f.write(bf.patchAbstractionCnv1_1+' sa.gain'+str(ind)+' '+bf.patchAbstractionCnv2_1+'\n')
        bf.resetObjInd()
        f.write(bf.patchAbstractionCnv1_2+ ' sa\ gain\ on\ amplitudes\ at\ order\ '+str(ind)+' '+bf.patchAbstractionCnv2_2+'\n')
        bf.incObjInd()
        f.write(bf.patchMiddleCredits)
        bf.incObjInd()
        bf.appendXText(f, 2.5, 1, 'message amp followed by the level in dB')
        #line 1 - inlet~
        in1_id = bf.appendXObj(f, 0, 1, 'inlet~')
        #inlet for the message amp+value
        in2_id = bf.appendXObj(f, 2, 1, 'inlet')
        #line 1.5 - snake~ out #ind
        snakeout_id = bf.appendXObj(f, 0, 1.5, 'snake~ out '+str(2*ind+1)+' -------------')
        #db2rms
        db2rms_id = bf.appendXObj(f, 2, 1.5, 'db2rms')
        #line 4 - snake~ in #ind
        snakein_id = bf.appendXObj(f, 0, 4, 'snake~ in '+str(2*ind+1)+' -------------')
        #line 5 - outlet~
        out_id = bf.appendXObj(f, 0, 5, 'outlet~')
        #line 3
        #multipliers *~ (ind )
        for j in range(ind+1):
            k = bf.appendXObj(f, j*0.5, 3, '*~')
        #comes back to the first
        mult_id = out_id + 1
        #writes the connections
        #connects the inlet~ to the snake~ out #ind
        bf.appendXConnect(f, in1_id, 0, snakeout_id, 0)
        #connects the inlet to the db2rms abstraction
        bf.appendXConnect(f, in2_id, 0, db2rms_id, 0)
        #connects the snake~ out # ind outputs to the first inputs of the different *~
        for j in range(ind+1):
            bf.appendXConnect(f, snakeout_id, j, mult_id+j, 0)
        #connects the output of db2rms to the second inputs of the different *~~
        for j in range(ind+1):
            bf.appendXConnect(f, db2rms_id, 0, mult_id+j, 1)
        #connects the outputs of the different *~to the inputs of snake~ in #ind
        for j in range(ind+1):
            bf.appendXConnect(f, mult_id+j, 0, snakein_id, j)
        #connects the phases out of the right outlets of snake_out to the right inlets of snake_in
        for j in range(ind):
            bf.appendXConnect(f, snakeout_id, j+ind+1, snakein_id, j+ind+1)
        #connects the output of snake~ in #ind
        bf.appendXConnect(f, snakein_id, 0, out_id, 0)
        f.close()
        
"""
_______________________________________________________
Generates the sa.convolution#ind abstractions
_______________________________________________________
"""   
def generate_saconvolution(dDir):
    for i in range (bf.maxAmbiOrder):
        ind = i + 1
        #opens a Pure Data file for the sa.convolution#ind.pd abstraction
        fileName = dDir+'/sa.convolution'+str(ind)+".pd"
        f = open(fileName, 'w')
        #writes the lines of the sa.convolution#ind.pd Pure Data abstraction
        #writes the objects
        f.write(bf.patchMiddleCanvas)
        f.write(bf.patchAbstractionCnv1_1+' sa.convolution'+str(ind)+' '+bf.patchAbstractionCnv2_1+'\n')
        bf.resetObjInd()
        f.write(bf.patchAbstractionCnv1_2+ ' sa\ convolution\ on\ amplitudes\ and\ phases\ at\ order\ '+str(ind)+' '+bf.patchAbstractionCnv2_2+'\n')
        bf.incObjInd()
        f.write(bf.patchMiddleCredits)
        bf.incObjInd()
        #line 1 - inlet~ 1
        in1_id = bf.appendXObj(f, 0, 1, 'inlet~')
        #line 1 - inlet~ 2
        in2_id = bf.appendXObj(f, 3, 1, 'inlet~')
        #line 1.5 - snake~ out 1
        snakeout1_id = bf.appendXObj(f, 0, 1.5, 'snake~ out '+str(2*ind+1)+' -------------')
        #line 1.5 - snake~ out 2
        snakeout2_id = bf.appendXObj(f, 3, 1.5, 'snake~ out '+str(2*ind+1)+' -------------')
        #line 4 - snake~ in
        snakein_id = bf.appendXObj(f, 0, 4, 'snake~ in '+str(2*ind+1)+' -------------')
        #line 5 - outlet~
        out_id = bf.appendXObj(f, 0, 5, 'outlet~')
        #line 3
        #multipliers *~ (ind+1)
        for j in range(ind+1):
            k = bf.appendXObj(f, j*0.5, 3, '*~')
        #comes back to the first
        mult_id = out_id + 1
        #addition +~
        for j in range(ind):
            k = bf.appendXObj(f, (j+ind+1)*0.5, 3, '+~')
        add_id = mult_id + ind + 1
        #
        #writes the connections
        #connects the inlet~ to the snake~ out 1
        bf.appendXConnect(f, in1_id, 0, snakeout1_id, 0)
        #connects the inlet to the snake~ out 2
        bf.appendXConnect(f, in2_id, 0, snakeout2_id, 0)
        #connects the snake~ out 1 first (ind+1) outputs to the first inputs of the different *~
        for j in range(ind+1):
            bf.appendXConnect(f, snakeout1_id, j, mult_id+j, 0)
        #connects the snake~ out 2 first (ind+1) outputs to the second inputs of the different *~
        for j in range(ind+1):
            bf.appendXConnect(f, snakeout2_id, j, mult_id+j, 1)
        #connects the outputs of the different *~ to the ind+1 firstinputs of snake~ in 
        for j in range(ind+1):
            bf.appendXConnect(f, mult_id+j, 0, snakein_id, j)
        #connects the last (ind) outputs of snake~ out 1 to the first inputs of the different +~~
        for j in range(ind):
            bf.appendXConnect(f, snakeout1_id, j+ind+1, add_id+j, 0)
        #connects the last (ind) outputs of snake~ out 2 to the second inputs of the different +~~
        for j in range(ind):
            bf.appendXConnect(f, snakeout2_id, j+ind+1, add_id+j, 1)
        #connects the outputs of the +~ to the last (ind) inputs of the snake~ in
        for j in range(ind):
            bf.appendXConnect(f, add_id+j, 0, snakein_id, ind+1+j)
        #connect the outputs of the different +~ to the 
        #connects the output of snake~ in to outlet~
        bf.appendXConnect(f, snakein_id, 0, out_id, 0)
        f.close()
        
        
"""
_______________________________________________________
Generates the sa.rotate#ind abstractions
_______________________________________________________
"""   
def generate_sarotate(dDir):
    for i in range (bf.maxAmbiOrder):
        ind = i + 1
        #opens a Pure Data file for the sa.encoder#ind.pd abstraction
        fileName = dDir+'/sa.rotate'+str(ind)+".pd"
        f = open(fileName, 'w')
        #writes the lines of the sa.encoder#ind.pd Pure Data abstraction
        #writes the objects
        f.write(bf.patchMiddleCanvas)
        f.write(bf.patchAbstractionCnv1_1+' sa.rotate'+str(ind)+' '+bf.patchAbstractionCnv2_1+'\n')
        bf.resetObjInd()
        f.write(bf.patchAbstractionCnv1_2+ ' spectral\ ambisonic\ rotate\ at\ order\ '+str(ind)+' '+bf.patchAbstractionCnv2_2+'\n')
        bf.incObjInd()
        f.write(bf.patchMiddleCredits)
        bf.incObjInd()
        
        #line 0.5 - loadbang
        lbng_id = bf.appendXObj(f, 2, 0.5, 'loadbang')
        #line 0.5 - spectral ambisonic bus
        in1_id = bf.appendXObj(f, 3, 0.5, 'inlet~')
        #inlet~ for the phase
        in2_id = bf.appendXObj(f, 4.5, 0.5, 'inlet~')
        #line 0.75 - initial value for the phase
        float_id = bf.appendXObj(f, 2, 0.75, 'float \$1')
        #line 1.5 - snake~ out
        snakeout_id = bf.appendXObj(f, 3, 1.5, 'snake~ out '+str(2*ind+1))
        #line 1.5 - phasesmoother abstraction
        phsmoo_id = bf.appendXObj(f, 4.5, 1.5, 'phasesmoother')
        #line 2 - *~ multipliers
        for j in range(ind):
            k = bf.appendXObj(f, 4.5+j*0.5, 2, '*~ '+str(j+1))
        #comes back to the first *~
        mult_id = phsmoo_id + 1
        #line 3 - snake~ in 
        snakein_id = bf.appendXObj(f, 3, 3, 'snake~ in '+str(2*ind+1))
        #line 4 - outlet~
        out_id = bf.appendXObj(f, 3, 4, 'outlet~')
        #adds the elements for the canvas (phase slider)
        numbox1_id = bf.appendXObj(f, 1.26, 0.68, 'else/numbox~ 6 10 100 #c0c0c4 #440008 10 0 0 0;')
        hsl1_id = bf.appendXObj(f, 0.21, 0.68, 'hsl 100 14 -1 1 0 0 empty empty phase -2 -10 0 10 #fcfcfc #000000 #000000 0 1;')
        #adds 1 dblecontrol abstractions
        dblec1_id = bf.appendXObj(f, 0, 1.25, 'dblectrl')
        #adds a bang to reset to default values
        bng_id = bf.appendXObj(f, 1.7, 0.37, 'bng 16 250 50 0 empty empty empty 0 -8 0 10 #fcfcfc #000000 #000000;')
        #adds +~ on line
        for j in range(ind):
            k = bf.appendXObj(f, 4+j*0.5, 2.5, '+~')
        add_id = bng_id + 1
        #adds the name of the abstraction
        #title_id = bf.appendXText(f, 0.15, 0.35, 'sa.encoder'+str(ind))
    
        #writes the connections
        #hsl1 to dblec 1
        bf.appendXConnect(f, hsl1_id, 0, dblec1_id, 0)
        #inlet~ 1 to dblec 1, dblec1 to numbox1, numbox1 to encoder, encoder to snake~ out
        bf.appendXConnect(f, in2_id, 0, dblec1_id, 1)
        bf.appendXConnect(f, dblec1_id, 0, numbox1_id, 0)
        bf.appendXConnect(f, numbox1_id, 0, phsmoo_id, 0)
        #connects loadbang to bng
        bf.appendXConnect(f, lbng_id, 0, bng_id, 0)
        #connects the message to the hslider
        bf.appendXConnect(f, float_id, 0, hsl1_id, 0)
        #
        #connects the first inlet~ to snake out~~
        bf.appendXConnect(f, in1_id, 0, snakeout_id, 0)
        #connects the outlet of phasesmoother to all the inlets of the *~~
        for j in range(ind):
            bf.appendXConnect(f, phsmoo_id, 0, mult_id+j, 0)
        #connects the outlets of the *~ to right inlet of +~~
        #connects the outlets of the +~ to the right inlets of snake~ in 
        #connects the right outlets of snake~ out to the left inlets of +~~
        for j in range(ind):
            bf.appendXConnect(f, mult_id+j, 0, add_id+j, 1)
            bf.appendXConnect(f, add_id+j, 0, snakein_id, ind+1+j)
            bf.appendXConnect(f, snakeout_id, j+ind+1, add_id+j, 0)
        #connects all the outlets of snake~ out to all the inlets of snake~ int
        for j in range(ind+1):
            bf.appendXConnect(f, snakeout_id, j, snakein_id, j)
        #connects the outlet of the snake~ in to the inlet of the outlet~
        bf.appendXConnect(f, snakein_id, 0, out_id, 0)
        
        #connects bang to message 0
        bf.appendXConnect(f, bng_id, 0, float_id, 0)
        #connects the right outlet of dblecntrl to the slider
        bf.appendXConnect(f, dblec1_id, 1, hsl1_id, 0)
        
        #canvas definition
        f.write('#X coords 0 -1 1 1 174 50 1 40 60;')
        
        f.close()