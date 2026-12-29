# -*- coding: utf-8 -*-

import os
import shutil
import tkinter as tkinter
from tkinter import filedialog


import pdgaBasicFunctions as bf
import pdgaHoaGeneration as hoag
import pdgaMcGeneration as mcg
import pdgaSaGeneration as sag
import pdgaCopyHelpPatches as chp
import pdgaCopyWholeLibrary as cwl
from distutils.dir_util import copy_tree

#origLibDir = '/Users/alainbonardi/Documents/Github/puredatageneralabstractions'
#destLibDir = '/Users/alainbonardi/Dropbox/faustFactory/puredatageneralabstractions_factory/generated_abstractions'

"""
_______________________________________________________
Global constants and variables for Pure Data patches
_______________________________________________________
"""

#
#global variables

#flags to run or not such or such generation
hoa_flag = True
mc_flag = True
sag_flag = True
chp_flag = True
cwl_flag = True


print("________________________________________________")
print("________________________________________________")
print("PURE DATA GENERATING ABSTRACTIONS===============")
print("LIBRARY GENERATION==============================")
print("________________________________________________")
print("________________________________________________")
print("\n\n\n")
#print("CHOOSE A FOLDER WHERE YOU WILL INCLUDE YOUR PURE DATA GENERATED ABSTRACTIONS FOLDER")
#choose a folder
#rootPath = filedialog.askdirectory()
#destLibDir = rootPath+'/generated_pdga_abstractions'
#provisional fixed directory
destLibDir = '/Users/alainbonardi/Library/CloudStorage/Dropbox/pythonFactory/puredatageneralabstractions_factory/pdga'
destLibDir2 = '/Users/alainbonardi/Documents/Pd/pdga'
#
if os.path.exists(destLibDir):
    print("Existing directory containing the original generated abstractions, the previous one is deleted")
    shutil.rmtree(destLibDir)
#we create a new folder for the generated abstractions
os.mkdir(destLibDir)

helpOrigDir = '/Users/alainbonardi/Documents/Github/puredatageneralabstractions/helpPatches'
  
#
print("________________________________________________")
print("________________________________________________")
print("STEPS#100 HOA GENERATION")
print("________________________________________________")
print("________________________________________________")
#
if (hoa_flag):
    #
    print("________________________________________________")
    print("STEP#101 GENERATING ENCODER ABSTRACTIONS")
    print("________________________________________________")
    hoag.generate_hoaencoder(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' hoa.encoder#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#102 GENERATING CONSTANT ENCODERS ABSTRACTIONS")
    print("________________________________________________")
    hoag.generate_hoacstencoder(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' hoa.cstencoder#ind.pd common abstractions generated')
    #
    print("________________________________________________")
    print("STEP#103 GENERATING ENCODING MODULE ABSTRACTIONS")
    print("________________________________________________")
    hoag.generate_hoaencodingmodule(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' hoa.encodingmodule#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#104 GENERATING DECODER BLOCK ABSTRACTIONS")
    print("________________________________________________")
    hoag.generate_hoadecoderblock(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' hoa.decoderblock#ind.pd common abstractions generated')
    #
    print("________________________________________________")
    print("STEP#105 GENERATING REGULAR DECODER ABSTRACTIONS")
    print("________________________________________________")
    hoag.generate_hoaregdecoder(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' hoa.regdecoder#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#106 GENERATING HOA COMPLETE DECODERS")
    print("________________________________________________")
    hoag.generate_hoadeco(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' hoa.decoder#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#107 GENERATING 2D PROJECTIONS")
    print("________________________________________________")
    hoag.generate_hoa2dprojection(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' hoa.2dprojection#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#108 GENERATING STEREO HOA DECODERS")
    print("________________________________________________")
    hoag.generate_hoastereodecoder(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' hoa.stereodecoder#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#109 GENERATING ELEMENTARY VBAP ABSTRACTIONS")
    print("________________________________________________")
    hoag.generate_vbap(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' vbap#ind_f.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#110 GENERATING HOA MAP ABSTRACTIONS")
    print("________________________________________________")
    hoag.generate_hoamap(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' hoa.map#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#111 GENERATING HOA SCOPE ABSTRACTIONS")
    print("________________________________________________")
    hoag.generate_hoa_sa_scope(destLibDir, 0)
    #hoa.scope generation
    print('=>'+str(bf.maxAmbiOrder)+' hoa.scope#ind.pd user abstractions generated')
    #
    '''
    print("________________________________________________")
    print("STEP#112 GENERATING HOA VBAP ABSTRACTIONS")
    print("________________________________________________")
    hoag.generate_hoavbap(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' hoa.vbap#ind.pd user abstractions generated')
    '''
    #
    print("________________________________________________")
    print("STEP#113 GENERATING HOA SYN DECORRELATION ABSTRACTIONS")
    print("________________________________________________")
    hoag.generate_hoasyndecorrelation(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' hoa.syndecorrelation#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#114 GENERATING HOA FX DECORRELATION ABSTRACTIONS")
    print("________________________________________________")
    hoag.generate_hoafxdecorrelation(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' hoa.fxdecorrelation#ind.pd user abstractions generated')
    #
    print("\n\n\n")
    
#
print("________________________________________________")
print("________________________________________________")
print("STEPS#200 MC GENERATION")
print("________________________________________________")
print("________________________________________________")
#
if (mc_flag):
    #
    print("________________________________________________")
    print("STEP#201 GENERATING GAIN ABSTRACTIONS")
    print("________________________________________________")
    mcg.generate_mcgain(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' mc.gain#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#202 GENERATING DUPLICATE ABSTRACTIONS")
    print("________________________________________________")
    mcg.generate_mcduplicate(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' mc.duplicate#ind_f.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#203 GENERATING MC METER ABSTRACTIONS")
    print("________________________________________________")
    mcg.generate_mcmeter(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' mc.meter#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#204 GENERATING SCALAR PRODUCT ABSTRACTIONS")
    print("________________________________________________")
    mcg.generate_mcsp(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' mc.sp#ind.pd common abstractions generated')
    #
    print("________________________________________________")
    print("STEP#205 GENERATING BUS MULT")
    print("________________________________________________")
    mcg.generate_mcbusmult(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' mc.busmult#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#206 GENERATING BUS PLUS")
    print("________________________________________________")
    mcg.generate_mcbusplus(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' mc.busplus#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#207 GENERATING BUS SELECTORS")
    print("________________________________________________")
    mcg.generate_mcbusselector(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' mc.busselector#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#208 GENERATING MC NORMALIZE ABSTRACTIONS")
    print("________________________________________________")
    mcg.generate_normalize(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' mc.normalize#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#209 GENERATING PLAYER ABSTRACTIONS")
    print("________________________________________________")
    mcg.generate_mcplayer(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' mc.player#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#210 GENERATING RECORDER ABSTRACTIONS")
    print("________________________________________________")
    mcg.generate_mcrecorder(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' mc.recorder#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#211 GENERATING STEREO ZERO PADDING ABSTRACTIONS")
    print("________________________________________________")
    mcg.generate_mczeropad(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' mc.stereozeropad#ind_f.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#212 GENERATING MC VBAP ABSTRACTIONS")
    print("________________________________________________")
    mcg.generate_mcvbap(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' mc.vbap#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#213 GENERATING MC NUMBOX ABSTRACTIONS")
    print("________________________________________________")
    mcg.generate_mcnumbox(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' mc.numbox#ind.pd user abstractions generated')   
    #
    print("________________________________________________")
    print("STEP#214 GENERATING MC MATRIX ABSTRACTIONS")
    print("________________________________________________")
    mcg.generate_mcmatrix(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' mc.matrix#ind.pd user abstractions generated')   
    #
    print("________________________________________________")
    print("STEP#215 GENERATING MC RAND ABSTRACTIONS")
    print("________________________________________________")
    mcg.generate_mcrand(destLibDir)
    print('=>'+str(bf.maxMatrixSize)+' mc.rand#ind.pd user abstractions generated')   
    #
    print("________________________________________________")
    print("STEP#216 GENERATING MC ADDSYNTH ABSTRACTIONS")
    print("________________________________________________")
    mcg.generate_mcaddsynth(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' mc.addsynth#ind.pd user abstractions generated')  
    #
    print("________________________________________________")
    print("STEP#217 GENERATING MC PAN ABSTRACTIONS")
    print("________________________________________________")
    mcg.generate_mcpan(destLibDir)
    print('=>'+str(2*bf.maxAmbiOrder+2)+' mc.pan#ind.pd user abstractions generated') 
    #
    print("\n\n\n")
#
print("________________________________________________")
print("________________________________________________")
print("STEPS#300 SPECTRAL AMBISONIC GENERATION")
print("________________________________________________")
print("________________________________________________")
#
if (sag_flag):
    print("________________________________________________")
    print("STEP#301 GENERATING SA AMBI TO SPECTRAL ABSTRACTIONS")
    print("________________________________________________")
    sag.generate_hoa2saAbstractions(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' sa.ambi2sa#ind.pd common abstractions generated')
    #
    print("________________________________________________")
    print("STEP#302 GENERATING SA SPECTRAL TO AMBI ABSTRACTIONS")
    print("________________________________________________")
    sag.generate_sa2hoaAbstractions(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' sa.sa2ambi#ind.pd common abstractions generated')
    #
    print("________________________________________________")
    print("STEP#303 GENERATING SA SPECTRAL ENCODERS")
    print("________________________________________________")
    sag.generate_saencoders(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' sa.encoder#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#304 GENERATING SA SCOPE ABSTRACTIONS")
    print("________________________________________________")
    hoag.generate_hoa_sa_scope(destLibDir, 1)
    #sa.scope generation
    print('=>'+str(bf.maxAmbiOrder)+' sa.scope#ind.pd user abstractions generated')
    #
    print("________________________________________________")
    print("STEP#305 GENERATING SA ADDSOURCE ABSTRACTIONS")
    print("________________________________________________")
    sag.generate_saAddSource(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' sa.addsource#ind.pd user abstractions generated')    
    #
    print("________________________________________________")
    print("STEP#306 GENERATING SA MAP ABSTRACTIONS")
    print("________________________________________________")
    sag.generate_samap(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' sa.map#ind.pd user abstractions generated')    
    #
    print("________________________________________________")
    print("STEP#307 GENERATING SA WIDEN ABSTRACTIONS")
    print("________________________________________________")
    sag.generate_sawiden(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' sa.widen#ind.pd user abstractions generated')   
    #
    print("________________________________________________")
    print("STEP#308 GENERATING SA FM MODULATION ABSTRACTIONS")
    print("________________________________________________")
    sag.generate_safmmod(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' sa.fmmod#ind.pd user abstractions generated')   
    #
    print("________________________________________________")
    print("STEP#309 GENERATING SA MURAIL MODULATION ABSTRACTIONS")
    print("________________________________________________")
    sag.generate_samurailmod(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' sa.murailmod#ind.pd user abstractions generated')    
    #
    print("________________________________________________")
    print("STEP#310 GENERATING SA GRANULATOR  ABSTRACTIONS")
    print("________________________________________________")
    sag.generate_sagranu(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' sa.granu#ind.pd user abstractions generated')    
    #
    print("________________________________________________")
    print("STEP#311 GENERATING SA GAIN  ABSTRACTIONS")
    print("________________________________________________")
    sag.generate_sagain(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' sa.gain#ind.pd user abstractions generated')    
    #
    print("________________________________________________")
    print("STEP#312 GENERATING SA CONVOLUTION  ABSTRACTIONS")
    print("________________________________________________")
    sag.generate_saconvolution(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' sa.convolution#ind.pd user abstractions generated')      
    #
    print("________________________________________________")
    print("STEP#313 GENERATING SA CONVOLUTION  ABSTRACTIONS")
    print("________________________________________________")
    sag.generate_sarotate(destLibDir)
    print('=>'+str(bf.maxAmbiOrder)+' sa.rotate#ind.pd user abstractions generated')        
    #
    print("\n\n\n")
#
print("________________________________________________")
print("________________________________________________")
print("STEPS#400 FILE COPY")
print("________________________________________________")
print("________________________________________________")
#
print("________________________________________________")
print("STEP#401 COPYING HELP PATCHES")
print("________________________________________________")
if (chp_flag):
    chp.copyHelpPatches(helpOrigDir, destLibDir)
    print('=> help patches copied') 
else:
    print('=> help patches not copied') 
#
print("________________________________________________")
print("STEP#402 COPYING THE WHOLE LIBRARY TO DESTLIBDIR")
print("________________________________________________")
if (cwl_flag):
    cwl.copyWholeLibrary(destLibDir)
    print('=> whole library copied to destLibDir') 
else:
    print('=> whole library not copied') 
#
print("________________________________________________")
print("STEP#403 COPYING THE WHOLE LIBRARY TO DESTLIBDIR2")
print("________________________________________________")
if (cwl_flag):
    copy_tree(destLibDir, destLibDir2)
    print('=> whole library copied to destLibDir2') 
else:
    print('=> whole library not copied') 
