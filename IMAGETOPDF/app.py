import tkinter as tk
from tkinter import filedialog 
from reportlab.pdfgen import canvas
from PIL import Image
import os

class ImageToPDFConverter:
    def __init__(self, root):
        self.root = root
        self.image_paths = []  # List to store selected image paths 
        self.output_pdf_name = tk.StringVar() # Variable to store output PDF name
        self.selected_images_listbox = tk.Listbox(root, selectmode = tk.MULTIPLE)  # Listbox to display selected images
        
        self.initialize_ui()  # Call method to initialize the UI components
        
    def initialize_ui(self):
        title_label = tk.Label(self.root, text="Image to PDF Converter", font=("Helvetica", 16, "bold"))  # Title label
        title_label.pack(pady = 10) # Pack title label with padding and padding is a property that adds space around the widget
        
        #Create and pack other UI components here (buttons, listbox, entry fields, etc.)
        select_images_button = tk.Button(self.root, text="Select Images", command=self.select_images)  # Title label
        select_images_button.pack(pady = (0, 10)) # Pack title label with padding and padding is a property that adds space around the widget
        
        
        self.selected_images_listbox.pack(pady=(0,10), fill=tk.BOTH, expand=True) # Pack listbox with padding, fill and expand properties(fill makes the widget expand to fill available space, expand allows it to grow when the window is resized)
        
        label = tk.Label(self.root, text="Output PDF Name:") # Label for output PDF name(not packed yet)
        label.pack(pady=(0,5)) # Pack label with padding
        
        pdf_name_entry = tk.Entry(self.root, textvariable=self.output_pdf_name, width=40, justify="center") # Entry field for output PDF name(why we call it textvariable? because it allows us to bind the entry field to a variable so that we can easily retrieve and update the value)
        pdf_name_entry.pack() # Pack entry field
        
        
        convert_button = tk.Button(self.root, text="Convert to PDF", command=self.convert_images_to_pdf)  # Button to trigger conversion(crete a button widget with text and command to call when clicked)
        convert_button.pack(pady=(20, 40)) # Pack convert button with padding
        
        
        
        def select_images(self):                     # Method to select images using file dialog(opens a file dialog to select multiple image files)
            self.image_paths = filedialog.askopenfilenames(title="Select Images", filetypes=[["Image Files", "*.png;*.jpg;*.jpeg;*.bmp;*.gif"]])  # Open file dialog to select images and store paths in image_paths list
            self.update_selected_images_Listbox()  # Update the listbox to display selected images
            
            
        def update_selected_images_Listbox(self):  # Method to update the listbox with selected images
            self.selected_images_listbox.delete(0, tk.END)            # Clear existing entries in the listbox and tk.END is a constant that represents the end of the listbox
            
            for image_path in self.image_paths:                     #loop through each selected image path
                _, image_path = os.path.split(image_path)  # Get the filename from the path using os.path.split
                self.selected_images_listbox.insert(tk.END, image_path)           # Insert the filename into the listbox at the end(tk.END)
                
        def convert_images_to_pdf(self):           #method to convert slected images to PDF
            if not self.image_paths:                #check if any images are slected 
               # tk.messagebox.showwarning("No Images Slected", "Please select images to convert.") # Show warning message if no images are selected
                return                             # Exit the method if no images are selected
            
            output_pdf_name = self.output_pdf_name.get() + ".pdf" if self.output_pdf_name.get() else "output.pdf"
            # Get the output PDF name from the entry field, default to "output.pdf" if empty and .get() method is used to retrieve the value of the StringVar and append ".pdf" extension
            
            pdf=canvas.Canvas(output_pdf_name,pagesize=(612,792))  # Create a new PDF canvas with specified page size(612x792 points is standard letter size
            
            for image_path in self.image_paths:             #loop through each selected image path and self.image_paths to use the image paths selected by the user
                img = Image.open(image_path)                # Open the image using image path
                available_width = 612                          # Available width on the PDF page
                available_height = 792                         # Available height on the PDF page
                scale_factor = min(available_width/img.width, available_height/img.height)  # Calculate scale factor to fit image within page why?(to maintain aspect ratio and fit within available space
                new_width = img.width * scale_factor          # Calculate new width after scaling  
                new_height = img.height * scale_factor        # Calculate new height after scaling
                x_centered = (612 - new_width) /2          # Calculate x position to center the image on the page why?(to center the image horizontally on the page)
                y_centered = (792 - new_height) /2          # Calculate y position to center the image on the page why?(to center the image vertically on the page
           
                pdf.setFillColor(255, 255, 255)            # Set fill color to white for the page background
                pdf.rect(0, 0, 612, 792, fill = 1)       # Draw a white rectangle to cover the entire page
                pdf.drawInlineImage(img, x_centered, y_centered, width=new_width, height=new_height)  # Draw the image on the PDF at calculated position with new dimensions
                pdf.showPage()                            # Move to the next page in the PDF and start a new page
                
                pdf.save()                                 # Save the PDF file
                tk.messagebox.showinfo("Conversion Complete", f"Images have been successfully converted to {output_pdf_name}")  # Show info message when conversion is complete
           
           
        
        
    def main():                        # Main function to run the application
      root = tk.Tk()                 # Create the main window
      root.title("Image to PDF")     # Set the title of the window
      converter = ImageToPDFConverter(root)  # Create an instance of the ImageToPDFConverter class (passing the root window
      #converter.initialize_ui()      # Initialize the user interface call the method to set up the UI components)
      root.geometry("400x600")       # Set the size of the window
      root.mainloop()                # Start the Tkinter event loop to run the application in simple words mainloop keeps the window open and responsive until the user closes it
                                    # It listens for events such as button clicks or key presses and updates the GUI accordingly
    
if __name__ == "__main__":          # If this script is run directly not imported as a module)
    main()                          # Call the main function to start the application                                    
    
        

        
