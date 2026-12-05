# -*- coding: utf-8 -*-
"""
Created on Wed Apr 12 00:33:00 2023

@author: PQV
"""

from pdf2docx import Converter

if __name__ == "__main__":
    import sys
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    print(output_file)
    
    pdf = input_file
    docx = output_file
    cv = Converter(pdf)
    cv.convert(docx)