# Password Generator 3.5
# Librarys
import PySimpleGUI as sg
import random as r
import pyperclip
import datetime

sg.theme('DarkGray12')
uni_font = "Arial", 13


# Vars
letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
letters_small = letters.lower()
numbers = '0123456789'
symbols = '!@$%-*&'
password_mix = ''
templates = ['Template #1', 'Template #2', 'Template #3']
numb = ['1','2','3','4','5','6','7','8','9','0']
Blet_ch = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
Slet_ch = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
vowels = ['a','e','i','o','u']
consonants = ['a','b','c','d','f','g','h','j','k','l','m','n','p','q','r','s','t','v','w','x','y','z']
sym_ch = ['!','@','$','%','-','*','&']
alright = False
alright_1 = False
alright_2 = False
alright_3 = False
alright_4 = False
mix_menu = 'This button combines all 4 generated passwords \ninto one and copies them. After that, you can put these passwords \ninto tables and they will be added to individual cells.'
trustworthy = 'This checkbox prevents generation of simple passwords from components \nthat are included in the generation.'
trustworthy_tmp = 'This checkbox prevents generating simple passwords in templates from components \nthat are included in the generation.'


# UI Components
components_left = [
    [sg.Text('Character count')],
    [sg.Slider(range=(4, 40), default_value=12, orientation='h', key='-PASS_LEN-')],
    [sg.Checkbox('123', key='-NUMB_BOX-', default=True)],
    [sg.Checkbox('ABC', key='-BIG_L_BOX-')],
    [sg.Checkbox('abc', key='-SMALL_L_BOX-', default=True)],
    [sg.Checkbox('!@%', key='-SYM_BOX-')],
    [sg.Checkbox('Special', key='-SPECIAL_GEN-')]
]

copy_size = 6, 1
components_right = [
    [sg.InputText('', size=(37,1), key='-OUTPUT1-'), sg.Button('Copy.', size=copy_size, key='-COPY_PASS_1-')],
    [sg.InputText('', size=(37,1), key='-OUTPUT2-'), sg.Button('Copy', size=copy_size, key='-COPY_PASS_2-')],
    [sg.InputText('', size=(37,1), key='-OUTPUT3-'), sg.Button('Copy', size=copy_size, key='-COPY_PASS_3-')],
    [sg.InputText('', size=(37,1), key='-OUTPUT4-'), sg.Button('Copy', size=copy_size, key='-COPY_PASS_4-')],
    [sg.Text()],
    [sg.Checkbox('Autocopy first line', size=(29,1), default=True, key='-AUTOCOPY_BOX-'), sg.Button('Generate', focus=True, size=(11,1), key='-GEN-')],
    [sg.Checkbox('Reliable', tooltip=trustworthy, default=True, key='-GOOD_GEN-'), sg.Checkbox('Reliable templates', size=(16,1), tooltip=trustworthy_tmp, default=False, key='-GOOD_TMP-'), sg.Button('Combine', tooltip=mix_menu, size=(10,1),key= '-MIX-')]
]

components_templ = [
    [sg.Button('Template #1', k='-TEMP_1-'),sg.Button('!', k='-!_TMP_1-'),sg.Button('Template #2', k='-TEMP_2-'),sg.Button('!', k='-!_TMP_2-'),sg.Button('Template #3',k='-TEMP_3-'),sg.Button('!', k='-!_TMP_3-'),sg.T(' '*32), sg.Button('Settings', k='-TMP_OPTIONS-')],
]

# Components packing
layout = [
    [
        sg.Column(components_left), sg.VSeparator(), sg.Column(components_right),
    ],
    [sg.HSeparator()],
    [sg.Column(components_templ)],
]

# Functions
def numb_add():
    global password
    password += numbers
def s_let_add():
    global password
    password += letters_small
def b_let_add():
    global password
    password += letters
def sym_add():
    global password
    password += symbols

def gen():
    global length, i, password_out
    if values['-SPECIAL_GEN-'] == True:
        password_out += r.choice(Blet_ch).upper()
        for i in range(3):
            password_out += r.choice(vowels)
            password_out += r.choice(consonants)
        password_out += r.choice(sym_ch)
        for i in range(2):
            password_out += r.choice(numb)
    elif values['-SPECIAL_GEN-'] == False:
        for i in range(length):
            password_out += r.choice(password)

def mix_all():
    global password_mix
    password_mix += values['-OUTPUT1-'] + '\n'
    password_mix += values['-OUTPUT2-'] + '\n'
    password_mix += values['-OUTPUT3-'] + '\n'
    password_mix += values['-OUTPUT4-']
    pyperclip.copy(password_mix)
    password_mix = ''
def temp_1():
    global password, length, data, f
    try:
        with open('template_1.txt', 'r+', encoding='UTF-8') as f:
            data = f.readlines()
            length = int(data[0])
            password = ''
            if data[1].strip() == 'True':
                numb_add()
            if data[2].strip() == 'True':
                s_let_add()
            if data[3].strip() == 'True':
                b_let_add()
            if data[4].strip() == 'True':
                sym_add()
    except FileNotFoundError:
        length = 12
        password = ''
        numb_add()
        s_let_add()
def temp_2():
    global password, length, data, f
    try:
        with open('template_2.txt', 'r', encoding='UTF-8') as f:
            data = f.readlines()
            length = int(data[0])
            password = ''
            if data[1].strip() == 'True':
                numb_add()
            if data[2].strip() == 'True':
                s_let_add()
            if data[3].strip() == 'True':
                b_let_add()
            if data[4].strip() == 'True':
                sym_add()
    except FileNotFoundError:
        length = 12
        password = ''
        numb_add()
        s_let_add()
        b_let_add()
        sym_add()
def temp_3():
    global password, length, data, f
    try:
        with open('template_3.txt', 'r+', encoding='UTF-8') as f:
            data = f.readlines()
            length = int(data[0])
            password = ''
            if data[1].strip() == 'True':
                numb_add()
            if data[2].strip() == 'True':
                s_let_add()
            if data[3].strip() == 'True':
                b_let_add()
            if data[4].strip() == 'True':
                sym_add()
    except FileNotFoundError:
        length = 20
        password = ''
        numb_add()
        s_let_add()
        b_let_add()
        sym_add()
def tmp_1_inform():
    global password, length, data, f,tmp_1_info
    try:
        with open('template_1.txt', 'r', encoding='UTF-8') as f:
            data = f.readlines()
            length = int(data[0])
            tmp_1_info = 'Password length - ' + str(length) + '\n'
            if data[1].strip() == 'True':
                tmp_1_info += 'Numbers' + '\n'
            if data[2].strip() == 'True':
                tmp_1_info += 'Lowercase letters' + '\n'
            if data[3].strip() == 'True':
                tmp_1_info += 'Uppercase letters' + '\n'
            if data[4].strip() == 'True':
                tmp_1_info += 'Symbols' + '\n'
        f.close()
    except FileNotFoundError:
        tmp_1_info = 'Password length - 12' + '\n'
        tmp_1_info += 'Numbers' + '\n'
        tmp_1_info += 'Small letters' + '\n'
    sg.popup(tmp_1_info, font=uni_font)
    tmp_1_info = ''
def tmp_2_info():
    global password, length, data, f, tmp_1_info
    try:
        with open('template_2.txt', 'r+', encoding='UTF-8') as f:
            data = f.readlines()
            length = int(data[0])
            tmp_1_info = 'Password length - ' + str(length) + '\n'
            if data[1].strip() == 'True':
                tmp_1_info += 'Numbers' + '\n'
            if data[2].strip() == 'True':
                tmp_1_info += 'Lowercase letters' + '\n'
            if data[3].strip() == 'True':
                tmp_1_info += 'Uppercase letters' + '\n'
            if data[4].strip() == 'True':
                tmp_1_info += 'Symbols' + '\n'
        f.close()
    except FileNotFoundError:
        tmp_1_info = 'Password length - 12' + '\n'
        tmp_1_info += 'Numbers' + '\n'
        tmp_1_info += 'Small letters' + '\n'
        tmp_1_info += 'Big letters' + '\n'
        tmp_1_info += 'Symbols' + '\n'
    sg.popup(tmp_1_info, font=uni_font)
    tmp_1_info = ''
def tmp_3_info():
    global password, length, data, f, tmp_1_info
    try:
        with open('template_3.txt', 'r', encoding='UTF-8') as f:
            data = f.readlines()
            length = int(data[0])
            tmp_1_info = 'Password length - ' + str(length) + '\n'
            if data[1].strip() == 'True':
                tmp_1_info += 'Numbers' + '\n'
            if data[2].strip() == 'True':
                tmp_1_info += 'Lowercase letters' + '\n'
            if data[3].strip() == 'True':
                tmp_1_info += 'Uppercase letters' + '\n'
            if data[4].strip() == 'True':
                tmp_1_info += 'Symbols' + '\n'
        f.close()
    except FileNotFoundError:
        tmp_1_info = 'Password length - 20' + '\n'
        tmp_1_info += 'Numbers' + '\n'
        tmp_1_info += 'Lowercase letters' + '\n'
        tmp_1_info += 'Uppercase letters' + '\n'
        tmp_1_info += 'Symbols' + '\n'
    sg.popup(tmp_1_info, font=uni_font)
    tmp_1_info = ''

def checker():
    global i, alright_1, alright_2, alright_3, alright_4, password_out
    # Small letters, big letters, symbols and numbers check
    if numbers in password and letters_small in password and letters in password and symbols in password:
        while True:
            for i in numb:
                if i in password_out:
                    alright_1 = True
                    break
                else:
                    alright_1 = False
            for i in Slet_ch:
                if i in password_out:
                    alright_2 = True
                    break
                else:
                    alright_2 = False
            for i in Blet_ch:
                if i in password_out:
                    alright_3 = True
                    break
                else:
                    alright_3 = False
            for i in sym_ch:
                if i in password_out:
                    alright_4 = True
                    break
                else:
                    alright_1 = False
            print(password_out)
            if alright_1 == False or alright_2 == False or alright_3 == False or alright_4 == False:
                password_out = ''
                gen()
            else:
                break
    # Small letters, big letters and numbers check
    if numbers in password and letters_small in password and letters in password:
        while True:
            for i in numb:
                if i in password_out:
                    alright_1 = True
                    break
                else:
                    alright_1 = False
            for i in Slet_ch:
                if i in password_out:
                    alright_2 = True
                    break
                else:
                    alright_2 = False
            for i in Blet_ch:
                if i in password_out:
                    alright_3 = True
                    break
                else:
                    alright_3 = False
            if alright_1 == False or alright_2 == False or alright_3 == False:
                password_out = ''
                gen()
            else:
                break
    # Small letters and numbers
    if numbers in password and letters_small in password:
        while True:
            for i in numb:
                if i in password_out:
                    alright_1 = True
                    break
                else:
                    alright_1 = False
            for i in Slet_ch:
                if i in password_out:
                    alright_2 = True
                    break
                else:
                    alright_2 = False
            if alright_1 == False or alright_2 == False:
                password_out = ''
                gen()
            else:
                break
    # Big letters and numbers
    if numbers in password and letters in password:
        while True:
            for i in numb:
                if i in password_out:
                    alright_1 = True
                    break
                else:
                    alright_1 = False
            for i in Blet_ch:
                if i in password_out:
                    alright_2 = True
                    break
                else:
                    alright_2 = False
            if alright_1 == False or alright_2 == False:
                password_out = ''
                gen()
            else:
                break
    else:
        pass
def passinlog():
    global now
    now = datetime.datetime.now()
    with open("logs_passwords.txt", 'a') as f:
        f.write(f"\n{now.strftime('%Y-%m-%d %H:%M:%S')} - {password}")
def passinlog_auto():
    global now
    now = datetime.datetime.now()
    with open("logs_passwords.txt", 'a') as f:
        f.write(f"\n[autocopy] {now.strftime('%Y-%m-%d %H:%M:%S')} - {password_out}")

window = sg.FlexForm('Password generator Standard+ Edition by GANTER',icon='gpgico.ico', grab_anywhere=False, auto_size_text=True,font=uni_font, layout=layout)

# Window functions
while True:
                                                        # Read window
    event, values = window.read()
                                                        # Generate button
    if event == '-GEN-':
        password = ''
        password_out = ''
        length = int(values['-PASS_LEN-'])
        if values['-NUMB_BOX-'] == True:
            numb_add()
        if values['-BIG_L_BOX-'] == True:
            b_let_add()
        if values['-SMALL_L_BOX-'] == True:
            s_let_add()
        if values['-SYM_BOX-'] == True:
            sym_add()
        if password != '':
            gen()
            if values['-GOOD_GEN-'] == True:
                checker()
        else:
            sg.popup('Select at least one component for the password.')
            continue
        window['-OUTPUT1-'].update(password_out)
        if values['-AUTOCOPY_BOX-'] == True:
            pyperclip.copy(password_out)
            passinlog_auto()
        password_out = ''
        gen()
        if values['-GOOD_GEN-'] == True:
            checker()
        window['-OUTPUT2-'].update(password_out)
        password_out = ''
        gen()
        if values['-GOOD_GEN-'] == True:
            checker()
        window['-OUTPUT3-'].update(password_out)
        password_out = ''
        gen()
        if values['-GOOD_GEN-'] == True:
            checker()
        window['-OUTPUT4-'].update(password_out)
        password_out = ''
                                                        # Template button №1
    if event == '-TEMP_1-':
        temp_1()
        password_out = ''
        gen()
        if values['-GOOD_TMP-'] == True:
                checker()
        window['-OUTPUT1-'].update(password_out)
        password_out = ''
        gen()
        if values['-GOOD_TMP-'] == True:
            checker()
        window['-OUTPUT2-'].update(password_out)
        password_out = ''
        gen()
        if values['-GOOD_TMP-'] == True:
            checker()
        window['-OUTPUT3-'].update(password_out)
        password_out = ''
        gen()
        if values['-GOOD_TMP-'] == True:
            checker()
        window['-OUTPUT4-'].update(password_out)
        password_out = ''
                                                        # Template button №2
    if event == '-TEMP_2-':
        temp_2()
        password_out = ''
        gen()
        if values['-GOOD_TMP-'] == True:
            checker()
        window['-OUTPUT1-'].update(password_out)
        password_out = ''
        gen()
        if values['-GOOD_TMP-'] == True:
            checker()
        window['-OUTPUT2-'].update(password_out)
        password_out = ''
        gen()
        if values['-GOOD_TMP-'] == True:
            checker()
        window['-OUTPUT3-'].update(password_out)
        password_out = ''
        gen()
        if values['-GOOD_TMP-'] == True:
            checker()
        window['-OUTPUT4-'].update(password_out)
        password_out = ''
                                                        # Template button №3
    if event == '-TEMP_3-':
        temp_3()
        password_out = ''
        gen()
        if values['-GOOD_TMP-'] == True:
            checker()
        window['-OUTPUT1-'].update(password_out)
        password_out = ''
        gen()
        if values['-GOOD_TMP-'] == True:
            checker()
        window['-OUTPUT2-'].update(password_out)
        password_out = ''
        gen()
        if values['-GOOD_TMP-'] == True:
            checker()
        window['-OUTPUT3-'].update(password_out)
        password_out = ''
        gen()
        if values['-GOOD_TMP-'] == True:
            checker()
        window['-OUTPUT4-'].update(password_out)
        password_out = ''
    if event == '-!_TMP_1-':
        tmp_1_inform()
    if event == '-!_TMP_2-':
        tmp_2_info()
    if event == '-!_TMP_3-':
        tmp_3_info()
                                                        # Copy button №1
    if event == '-COPY_PASS_1-':
        password = values['-OUTPUT1-']
        pyperclip.copy(password)
        passinlog()
        password = ''
                                                        # Copy button №2
    if event == '-COPY_PASS_2-':
        password = values['-OUTPUT2-']
        pyperclip.copy(password)
        passinlog()
        password = ''
                                                        # Copy button №3
    if event == '-COPY_PASS_3-':
        password = values['-OUTPUT3-']
        pyperclip.copy(password)
        passinlog()
        password = ''
                                                        # Copy button №4
    if event == '-COPY_PASS_4-':
        password = values['-OUTPUT4-']
        pyperclip.copy(password)
        passinlog()
        password = ''
                                                        # Mix button
    if event == '-MIX-':
        if values['-OUTPUT1-'] != '' and values['-OUTPUT2-'] != '' and values['-OUTPUT3-'] != '' and values['-OUTPUT4-'] != '':
            mix_all()
        else:
            sg.popup('Unable to generate empty passwords')
                                                        # Close validator
    if event == '-TMP_OPTIONS-':
        layout2 = [
        [sg.Combo(templates, size=(20, 1), default_value=templates[0], readonly=True, k='-CHOOSE_TEMPL-')],
        [sg.Checkbox('123', default=True, k='-NUMB_ADD-')],
        [sg.Checkbox('abc', default=True, k='-SMALL_LETT_ADD-')],
        [sg.Checkbox('ABC', default=False, k='-BIG_LETT_ADD-')],
        [sg.Checkbox('!@%', default=False, k='-SYM_ADD-')],
        [sg.Slider(range=(4, 40), default_value=12, orientation='h', key='-LEN_ADD-')],
        [sg.Submit('Save', k='-SAVE-'), sg.Button('Close', k='-CLOSE-')]
        ]

        helper = sg.FlexForm('Template Editor by GANTER (Standard+ only)', layout=layout2, font=uni_font)

        while True:
            event, values = helper.read()
            if event == '-CLOSE-' or event == sg.WINDOW_CLOSED:
                break
            if event == '-SAVE-':
                NUMB = False
                SLETTER = False
                BLETTER = False
                SYM = False
                length = int(values['-LEN_ADD-'])
                if values['-NUMB_ADD-'] == True:
                    NUMB = True
                if values['-SMALL_LETT_ADD-'] == True:
                    SLETTER = True
                if values['-BIG_LETT_ADD-'] == True:
                    BLETTER = True
                if values['-SYM_ADD-'] == True:
                    SYM = True
                templ_chsr = values['-CHOOSE_TEMPL-']
                if templ_chsr == templates[0]:
                    with open('template_1.txt', 'w') as f:
                        f.write(f'{length}\n{NUMB}\n{SLETTER}\n{BLETTER}\n{SYM}')
                    sg.Popup(f'{templates[0]} saved')
                elif templ_chsr == templates[1]:
                    with open('template_2.txt', 'w') as f:
                        f.write(f'{length}\n{NUMB}\n{SLETTER}\n{BLETTER}\n{SYM}')
                    sg.Popup(f'{templates[1]} saved')
                elif templ_chsr == templates[2]:
                    with open('template_3.txt', 'w') as f:
                        f.write(f'{length}\n{NUMB}\n{SLETTER}\n{BLETTER}\n{SYM}')
                    sg.Popup(f'{templates[2]} saved')
        helper.close()
        continue
    if event == sg.WINDOW_CLOSED:
        break