"""
Reusable CustomTkinter UI components optimized for 50+ age group.
Large fonts, clear labels, and intuitive controls.
"""

import customtkinter as ctk
from tkinter import filedialog, messagebox
from typing import Callable, Optional, List
import logging


# Theme and styling constants
LARGE_FONT = ("Arial", 16, "bold")
MEDIUM_FONT = ("Arial", 14)
SMALL_FONT = ("Arial", 12)
BUTTON_HEIGHT = 60
BUTTON_WIDTH = 200
PADDING = 20


class LargeButton(ctk.CTkButton):
    """Large, easy-to-click button."""
    
    def __init__(self, master, text: str, command: Callable, **kwargs):
        super().__init__(
            master,
            text=text,
            command=command,
            font=LARGE_FONT,
            height=kwargs.pop('height', BUTTON_HEIGHT),
            width=kwargs.pop('width', BUTTON_WIDTH),
            corner_radius=10,
            **kwargs
        )


class LargeLabel(ctk.CTkLabel):
    """Large, readable label."""
    
    def __init__(self, master, text: str = "", **kwargs):
        super().__init__(
            master,
            text=text,
            font=kwargs.pop('font', MEDIUM_FONT),
            **kwargs
        )


class TitleLabel(ctk.CTkLabel):
    """Title label for screens."""
    
    def __init__(self, master, text: str, **kwargs):
        super().__init__(
            master,
            text=text,
            font=LARGE_FONT,
            **kwargs
        )


class FileSelector(ctk.CTkFrame):
    """File selection widget with browse button."""
    
    def __init__(self, master, label_text: str, file_types: List[tuple],
                 on_file_selected: Optional[Callable[[str], None]] = None,
                 browse_text: str = "📁 Browse Files",
                 no_file_text: str = "No file selected"):
        super().__init__(master)
        
        self.file_types = file_types
        self.on_file_selected = on_file_selected
        self.selected_file = None
        self.no_file_text = no_file_text
        
        # Label
        self.label = LargeLabel(self, text=label_text)
        self.label.pack(pady=(0, 10))
        
        # File path display
        self.file_path_var = ctk.StringVar(value=no_file_text)
        self.file_path_label = ctk.CTkLabel(
            self,
            textvariable=self.file_path_var,
            font=SMALL_FONT,
            text_color="gray"
        )
        self.file_path_label.pack(pady=(0, 10))
        
        # Browse button
        self.browse_btn = LargeButton(
            self,
            text=browse_text,
            command=self._browse_file,
            height=50
        )
        self.browse_btn.pack()
    
    def _browse_file(self):
        """Open file browser dialog."""
        filename = filedialog.askopenfilename(
            title="Select File",
            filetypes=self.file_types
        )
        
        if filename:
            self.selected_file = filename
            # Show shortened path
            if len(filename) > 50:
                display_name = "..." + filename[-47:]
            else:
                display_name = filename
            self.file_path_var.set(display_name)
            
            if self.on_file_selected:
                self.on_file_selected(filename)
    
    def get_file(self) -> Optional[str]:
        """Get selected file path."""
        return self.selected_file
    
    def clear(self):
        """Clear selection."""
        self.selected_file = None
        self.file_path_var.set(self.no_file_text)


class ProgressFrame(ctk.CTkFrame):
    """Progress display with bar and status message."""
    
    def __init__(self, master):
        super().__init__(master)
        
        # Progress bar
        self.progress_bar = ctk.CTkProgressBar(self, width=400, height=25)
        self.progress_bar.pack(pady=(0, 10))
        self.progress_bar.set(0)
        
        # Status label
        self.status_var = ctk.StringVar(value="Ready")
        self.status_label = LargeLabel(self, textvariable=self.status_var)
        self.status_label.pack()
        
        # Percentage label
        self.percent_var = ctk.StringVar(value="0%")
        self.percent_label = ctk.CTkLabel(
            self,
            textvariable=self.percent_var,
            font=SMALL_FONT
        )
        self.percent_label.pack(pady=(5, 0))
    
    def update(self, progress: float, message: str = ""):
        """
        Update progress.
        
        Args:
            progress: Progress value between 0 and 1
            message: Status message to display
        """
        self.progress_bar.set(progress)
        self.percent_var.set(f"{int(progress * 100)}%")
        if message:
            self.status_var.set(message)
    
    def reset(self):
        """Reset progress to 0."""
        self.progress_bar.set(0)
        self.percent_var.set("0%")
        self.status_var.set("Ready")


class VoiceSelector(ctk.CTkFrame):
    """Voice selection widget."""
    
    def __init__(self, master, voices: List[str], default_voices: List[str], language: str = "English"):
        super().__init__(master)
        
        self.voices = voices
        
        # Import translations
        from translations import get_text
        
        # Label
        label = LargeLabel(self, text=get_text(language, 'select_voices'))
        label.pack(pady=(0, 10))
        
        # Voice 1
        self.voice1_var = ctk.StringVar(value=default_voices[0] if default_voices else voices[0])
        voice1_label = ctk.CTkLabel(self, text=get_text(language, 'voice_1'), font=MEDIUM_FONT)
        voice1_label.pack(pady=(5, 0))
        self.voice1_menu = ctk.CTkOptionMenu(
            self,
            values=voices,
            variable=self.voice1_var,
            font=MEDIUM_FONT,
            width=250,
            height=40
        )
        self.voice1_menu.pack(pady=(0, 10))
        
        # Voice 2
        self.voice2_var = ctk.StringVar(value=default_voices[1] if len(default_voices) > 1 else voices[1])
        voice2_label = ctk.CTkLabel(self, text=get_text(language, 'voice_2'), font=MEDIUM_FONT)
        voice2_label.pack(pady=(5, 0))
        self.voice2_menu = ctk.CTkOptionMenu(
            self,
            values=voices,
            variable=self.voice2_var,
            font=MEDIUM_FONT,
            width=250,
            height=40
        )
        self.voice2_menu.pack()
    
    def get_voices(self) -> List[str]:
        """Get selected voices."""
        return [self.voice1_var.get(), self.voice2_var.get()]


class VolumeSlider(ctk.CTkFrame):
    """Volume slider with percentage display."""
    
    def __init__(self, master, label_text: str, default_value: int = 20,
                 min_value: int = 0, max_value: int = 50):
        super().__init__(master)
        
        self.min_value = min_value
        self.max_value = max_value
        
        # Label
        label = LargeLabel(self, text=label_text)
        label.pack(pady=(0, 10))
        
        # Value display
        self.value_var = ctk.StringVar(value=f"{default_value}%")
        value_label = ctk.CTkLabel(
            self,
            textvariable=self.value_var,
            font=LARGE_FONT,
            text_color="#1f6aa5"
        )
        value_label.pack(pady=(0, 10))
        
        # Slider
        self.slider = ctk.CTkSlider(
            self,
            from_=min_value,
            to=max_value,
            number_of_steps=max_value - min_value,
            width=300,
            height=25,
            command=self._on_slider_change
        )
        self.slider.set(default_value)
        self.slider.pack()
    
    def _on_slider_change(self, value):
        """Update value display when slider changes."""
        self.value_var.set(f"{int(value)}%")
    
    def get_value(self) -> int:
        """Get current slider value."""
        return int(self.slider.get())
    
    def set_value(self, value: int):
        """Set slider value."""
        self.slider.set(value)


def show_info(title: str, message: str):
    """Show information dialog."""
    messagebox.showinfo(title, message)


def show_error(title: str, message: str):
    """Show error dialog."""
    logging.error(f"{title}: {message}")
    messagebox.showerror(title, message)


def show_warning(title: str, message: str):
    """Show warning dialog."""
    logging.warning(f"{title}: {message}")
    messagebox.showwarning(title, message)


def ask_yes_no(title: str, message: str) -> bool:
    """Show yes/no dialog."""
    return messagebox.askyesno(title, message)


def select_directory(title: str = "Select Directory") -> Optional[str]:
    """Open directory selection dialog."""
    return filedialog.askdirectory(title=title)


def save_file_dialog(title: str, default_ext: str, file_types: List[tuple], 
                     default_filename: str = None) -> Optional[str]:
    """
    Show save file dialog.
    
    Args:
        title: Dialog title
        default_ext: Default extension (e.g., '.mp3')
        file_types: List of (description, pattern) tuples
        default_filename: Default filename to suggest
    
    Returns:
        Selected file path or None
    """
    kwargs = {
        "title": title,
        "defaultextension": default_ext,
        "filetypes": file_types
    }
    
    if default_filename:
        kwargs["initialfile"] = default_filename
    
    return filedialog.asksaveasfilename(**kwargs)

