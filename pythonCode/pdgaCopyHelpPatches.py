#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import shutil
import pdgaBasicFunctions as bf

"""
_______________________________________________________
Copies the help patches for all abstractions
_______________________________________________________
"""   
def copyHelpPatches(dir1, dir2):
    f = '/doubledelay-help.pd'
    shutil.copy(dir1+f, dir2+f)
    #
    f = '/flanger-help.pd'
    shutil.copy(dir1+f, dir2+f)
    #
    f = '/gt~-help.pd'
    shutil.copy(dir1+f, dir2+f)
    #
    f = '/hoa.decoder-help.pd'
    #full decoders
    for n in range(bf.maxAmbiOrder):
        for p in range(4, 2*bf.maxAmbiOrder+2+1):
            shutil.copy(dir1+f, dir2+'/hoa.decoder'+str(n+1)+'_'+str(p)+'-help.pd')
    #regular decoders
    for n in range(bf.maxAmbiOrder):
        shutil.copy(dir1+f, dir2+'/hoa.regdecoder'+str(n+1)+'-help.pd')
    #regular decoders
    for n in range(bf.maxAmbiOrder):
        shutil.copy(dir1+f, dir2+'/hoa.stereodecoder'+str(n+1)+'-help.pd')
    #decoder1
    shutil.copy(dir1+f, dir2+'/decoder1-help.pd')
    #
    f = '/hoa.encoder-help.pd'
    #hoa encoders
    for n in range(bf.maxAmbiOrder):
        shutil.copy(dir1+f, dir2+'/hoa.encoder'+str(n+1)+'-help.pd')
    #encoder1
    shutil.copy(dir1+f, dir2+'/encoder1-help.pd')
    #
    f = '/sa.encoder-help.pd'
    #sa encoders
    for n in range(bf.maxAmbiOrder):
        shutil.copy(dir1+f, dir2+'/sa.encoder'+str(n+1)+'-help.pd')
    #
    f = '/hoa.map-help.pd'
    #hoa maps
    for n in range(bf.maxAmbiOrder):
        shutil.copy(dir1+f, dir2+'/hoa.map'+str(n+1)+'-help.pd')
    #
    f = '/sa.map-help.pd'
    #sa maps
    for n in range(bf.maxAmbiOrder):
        shutil.copy(dir1+f, dir2+'/sa.map'+str(n+1)+'-help.pd')
    #
    f = '/sa.widen-help.pd'
    #sa widens
    for n in range(bf.maxAmbiOrder):
        shutil.copy(dir1+f, dir2+'/sa.widen'+str(n+1)+'-help.pd')
    #vbap without vbap1
    '''
    f = '/hoa.vbap-help.pd'
    for n in range(2*bf.maxAmbiOrder+1):
        shutil.copy(dir1+f, dir2+'/hoa.vbap'+str(n+2)+'-help.pd')
    '''
    #hoa.scopes
    f = '/hoa.scope-help.pd'
    for n in range(bf.maxAmbiOrder):
        shutil.copy(dir1+f, dir2+'/hoa.scope'+str(n+1)+'-help.pd')
    #sa.scopes
    f = '/sa.scope-help.pd'
    for n in range(bf.maxAmbiOrder):
        shutil.copy(dir1+f, dir2+'/sa.scope'+str(n+1)+'-help.pd')
    #sa.fmmod
    f = '/sa.fmmod-help.pd'
    for n in range(bf.maxAmbiOrder):
        shutil.copy(dir1+f, dir2+'/sa.fmmod'+str(n+1)+'-help.pd')
    #sa.murailmod
    f = '/sa.murailmod-help.pd'
    for n in range(bf.maxAmbiOrder):
        shutil.copy(dir1+f, dir2+'/sa.murailmod'+str(n+1)+'-help.pd')
    #sa.granu
    f = '/sa.granu-help.pd'
    for n in range(bf.maxAmbiOrder):
        shutil.copy(dir1+f, dir2+'/sa.granu'+str(n+1)+'-help.pd')
    #sa.gain
    f = '/sa.gain-help.pd'
    for n in range(bf.maxAmbiOrder):
        shutil.copy(dir1+f, dir2+'/sa.gain'+str(n+1)+'-help.pd')
    #sa.convolution
    f = '/sa.convolution-help.pd'
    for n in range(bf.maxAmbiOrder):
        shutil.copy(dir1+f, dir2+'/sa.convolution'+str(n+1)+'-help.pd')
    #sa.rotation
    f = '/sa.rotate-help.pd'
    for n in range(bf.maxAmbiOrder):
        shutil.copy(dir1+f, dir2+'/sa.rotate'+str(n+1)+'-help.pd')
    #sa.overview
    f = '/sa.overview.pd'
    shutil.copy(dir1+f, dir2+f)
    #hoa.overview
    f = '/hoa.overview.pd'
    shutil.copy(dir1+f, dir2+f)
    #util.overview
    f = '/util.overview.pd'
    shutil.copy(dir1+f, dir2+f)
    #pdga.overview
    f = '/pdga.overview.pd'
    shutil.copy(dir1+f, dir2+f)
    #hoa.syndecorrelation
    f = '/hoa.syndecorrelation-help.pd'
    for n in range(bf.maxAmbiOrder):
        shutil.copy(dir1+f, dir2+'/hoa.syndecorrelation'+str(n+1)+'-help.pd')
    #hoa.fxdecorrelation
    f = '/hoa.fxdecorrelation-help.pd'
    for n in range(bf.maxAmbiOrder):
        shutil.copy(dir1+f, dir2+'/hoa.fxdecorrelation'+str(n+1)+'-help.pd')
    #
    f = '/looper-help.pd'
    shutil.copy(dir1+f, dir2+f)
    #
    f = '/mc.busmult-help.pd'
    for n in range(2*bf.maxAmbiOrder+2):
        shutil.copy(dir1+f, dir2+'/mc.busmult'+str(n+1)+'-help.pd')
    #
    f = '/mc.busplus-help.pd'
    for n in range(2*bf.maxAmbiOrder+2):
        shutil.copy(dir1+f, dir2+'/mc.busplus'+str(n+1)+'-help.pd')
    #
    f = '/mc.busselector-help.pd'
    for n in range(2*bf.maxAmbiOrder+2):
        shutil.copy(dir1+f, dir2+'/mc.busselector'+str(n+1)+'-help.pd')
    #
    f = '/mc.normalize-help.pd'
    for n in range(2*bf.maxAmbiOrder+2):
        shutil.copy(dir1+f, dir2+'/mc.normalize'+str(n+1)+'-help.pd')
    #
    f = '/mc.gain-help.pd'
    #mc.gain
    for n in range(2*bf.maxAmbiOrder+2):
        shutil.copy(dir1+f, dir2+'/mc.gain'+str(n+1)+'-help.pd')
    #gain
    shutil.copy(dir1+f, dir2+'/gain-help.pd')
    #
    f = '/mc.duplicate-help.pd'
    for n in range(2*bf.maxAmbiOrder+1):
        shutil.copy(dir1+f, dir2+'/mc.duplicate'+str(n+2)+'-help.pd')
    #
    f = '/mc.numbox-help.pd'
    for n in range(2*bf.maxAmbiOrder+2):
        shutil.copy(dir1+f, dir2+'/mc.numbox'+str(n+1)+'-help.pd')
    #
    f = '/mc.sp-help.pd'
    for n in range(2*bf.maxAmbiOrder+2):
        shutil.copy(dir1+f, dir2+'/mc.sp'+str(n+1)+'-help.pd')
    #
    f = '/mc.rand-help.pd'
    for n in range(2*bf.maxAmbiOrder+2):
        shutil.copy(dir1+f, dir2+'/mc.rand'+str(n+1)+'-help.pd')
    #
    f = '/mc.addsynth-help.pd'
    for n in range(2*bf.maxAmbiOrder+2):
        shutil.copy(dir1+f, dir2+'/mc.addsynth'+str(n+1)+'-help.pd')
    #
    f = '/mc.matrix-help.pd'
    for n1 in range(bf.maxMatrixSize):
        for n2 in range(bf.maxMatrixSize): 
            shutil.copy(dir1+f, dir2+'/mc.matrix'+str(n1+1)+'_'+str(n2+1)+'-help.pd')
    #
    f = '/mc.player-help.pd'
    #mc.player
    for n in range(2*bf.maxAmbiOrder+2):
        shutil.copy(dir1+f, dir2+'/mc.player'+str(n+1)+'-help.pd')
    #player
    shutil.copy(dir1+f, dir2+'/player-help.pd')
    #stereoplayer
    shutil.copy(dir1+f, dir2+'/stereoplayer-help.pd')
    #quadriplayer
    shutil.copy(dir1+f, dir2+'/quadriplayer-help.pd')
    #
    f = '/mc.recorder-help.pd'
    #mc.recorder
    for n in range(2*bf.maxAmbiOrder+2):
        shutil.copy(dir1+f, dir2+'/mc.recorder'+str(n+1)+'-help.pd')
    #recorder
    shutil.copy(dir1+f, dir2+'/recorder-help.pd')
    #stereorecorder
    shutil.copy(dir1+f, dir2+'/stereorecorder-help.pd') 
    #
    f = '/mc.meter-help.pd'
    #meter
    shutil.copy(dir1+f, dir2+f)
    #mc.meter
    for n in range(2*bf.maxAmbiOrder+2):
        shutil.copy(dir1+f, dir2+'/mc.meter'+str(n+1)+'-help.pd')
    #
    f = '/multisource-help.pd'
    shutil.copy(dir1+f, dir2+f)
    #
    f = '/musdelay-help.pd'
    shutil.copy(dir1+f, dir2+f)
    #
    f = '/mypong-help.pd'
    shutil.copy(dir1+f, dir2+f)
    #
    f = '/rtgranu-help.pd'
    shutil.copy(dir1+f, dir2+f)
    #
    f = '/scope-help.pd'
    shutil.copy(dir1+f, dir2+f)
    #
    f = '/lfo-help.pd'
    shutil.copy(dir1+f, dir2+f)
    #
    f = '/selector2-help.pd'
    #selector2
    shutil.copy(dir1+f, dir2+f)
    #selector2-mod
    shutil.copy(dir1+f, dir2+'/selector2-mod-help.pd')
    #
    f = '/simpleharmo-help.pd'
    shutil.copy(dir1+f, dir2+f)
    #
    f = '/spectrogram-help.pd'
    shutil.copy(dir1+f, dir2+f)
    #
    f = '/sa.addsource-help.pd'
    #sa addsource
    for n in range(bf.maxAmbiOrder):
        shutil.copy(dir1+f, dir2+'/sa.addsource'+str(n+1)+'-help.pd')