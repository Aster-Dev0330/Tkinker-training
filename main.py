import tkinter

class Application(tkinter.Frame):
    def __init__(self,root=None):
        super().__init__(root, width=380, height=280,
                         borderwidth=1, relief='groove')
        
        self.root = root
        self.pack()
        self.pack_propagate(0)
        self.create_widgets()

    def create_widgets(self):
        button = tkinter.Button(self, text= '実行', command=self.submit)
        button.pack()

        '''
        message = tkinter.Message(self, text= "これはアスターのアプリです", width=200)
        message.pack()
        
        label = tkinter.Label(self, text= "ラベル１")
        label.pack()

        self.is_student = tkinter.BooleanVar()
        chk_btn = tkinter.Checkbutton(self, text="学生", variable=self.is_student)
        chk_btn.pack()
        
        self.selected_radio = tkinter.StringVar()
        radio_1 = tkinter.Radiobutton(self, text="A型", value='A', variable=self.selected_radio)
        radio_2 = tkinter.Radiobutton(self, text="B型", value='B', variable=self.selected_radio)
        radio_3 = tkinter.Radiobutton(self, text="O型", value='O', variable=self.selected_radio)
        radio_4 = tkinter.Radiobutton(self, text="AB型", value='AB', variable=self.selected_radio)
        
        radio_1.pack()
        radio_2.pack()
        radio_3.pack()
        radio_4.pack()
        
        self.items = ['東京都', '千葉県', '埼玉県', '茨城県', '神奈川県']
        list_item = tkinter.StringVar(value=self.items)
        self.list_box = tkinter.Listbox(self, listvariable=list_item)
        self.list_box.pack()

        
        items = ['A型', 'B型', 'O型', 'AB型']
        self.sp = tkinter.Spinbox(self, state='readonly', values=items)
        self.sp.pack()
        '''

        menu = tkinter.Menu(self.root)
        menu1 = tkinter.Menu(menu, tearoff=False)
        menu1.add_command(label="画面設定" ,command=self.screen_setting)
        menu1.add_command(label="音量設定" ,command=self.volume_setting)

        menu.add_cascade(label="設定", menu=menu1)
        self.root.config(menu=menu)
    
    def screen_setting(self):
        print("画面設定が押されました")

    def volume_setting(self):
        print("音量設定が押されました")



    def submit(self):
        print("ボタンが押されました")
        # print(self.selected_radio.get())
        # selected_index = self.list_box.curselection()[0]
        # print(self.items[selected_index])
        print(self.sp.get())


def main():

    root = tkinter.Tk()
    root.title("アスターアプリ")
    root.geometry('400x300')

    app = Application(root=root)

    app.mainloop()


if __name__ == "__main__":
    main()
