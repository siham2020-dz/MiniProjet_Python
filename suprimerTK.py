# -*- coding: utf-8 -*-
"""
Created on Sun Nov 23 18:47:54 2025

@author: ghano_vjvz56o
"""

import tkinter as tk

# Fermer toute fenêtre Tkinter encore ouverte
if tk._default_root is not None:
    try:
        tk._default_root.destroy()
    except:
        pass
