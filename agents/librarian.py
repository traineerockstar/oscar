import os
import gdown
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import pickle

class Librarian:
    def __init__(self, base_dir="FSD_PRO_DATA"):
        self.base_dir = base_dir
        if not os.path.exists(self.base_dir):
            os.makedirs(self.base_dir)
        
        self.credentials_file = 'credentials.json'
        self.token_file = 'token.pickle'
        self.scopes = ['https://www.googleapis.com/auth/drive.readonly']

    def authenticate(self):
        """Authenticates with Google Drive API."""
        creds = None
        if os.path.exists(self.token_file):
            with open(self.token_file, 'rb') as token:
                try:
                    creds = pickle.load(token)
                except Exception:
                    pass
        
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                if os.path.exists(self.credentials_file):
                    flow = InstalledAppFlow.from_client_secrets_file(
                        self.credentials_file, self.scopes)
                    creds = flow.run_local_server(port=0)
                else:
                    return None
            
            with open(self.token_file, 'wb') as token:
                pickle.dump(creds, token)

        return creds

    def download_folder(self, folder_id, output_folder=None):
        """Downloads a folder from Google Drive."""
        if output_folder is None:
            output_folder = self.base_dir

        print(f"[@Librarian] Attempting to download contents of Folder ID: {folder_id}")
        
        # Known subfolders to try if main fails (extracted from previous scan attempts)
        known_subfolders = {
            "Dishwashers": "12Kqh4VDEyhRP00JK_NxhzZiD7Qxk7C6x",
            "Error Code PDFs": "1-cCc3P7O6ek7p92MD2fEFvgO7gf96eyE",
            "Fault codes": "1B_3OfMuGFuIwC9c4n3wNVJnHLVk2zMy2"
            # Skipping Fridge Freezers (1GeD-HT79jXvQ_JD_zEu9ni3gC0Jo9TmX) as it hits the 50 file limit
        }

        # Try gdown on main folder
        try:
            url = f'https://drive.google.com/drive/folders/{folder_id}'
            gdown.download_folder(url, output=output_folder, quiet=False, use_cookies=False)
            print("[@Librarian] Main folder download successful.")
        except Exception as e:
            print(f"[@Librarian] Main folder download failed: {e}")
            print("[@Librarian] Attempting Tactical Recovery of sub-folders...")
            
            for name, sub_id in known_subfolders.items():
                print(f"[@Librarian] Extracting sub-sector: {name} ({sub_id})")
                try:
                    sub_url = f'https://drive.google.com/drive/folders/{sub_id}'
                    # Download to a specific subfolder to keep organization
                    target_dir = os.path.join(output_folder, name)
                    if not os.path.exists(target_dir):
                        os.makedirs(target_dir)
                    gdown.download_folder(sub_url, output=target_dir, quiet=False, use_cookies=False)
                except Exception as sub_e:
                     print(f"[@Librarian] Failed to extract {name}: {sub_e}")

        # Return whatever we managed to get
        return self.list_files(output_folder)

    def list_files(self, directory):
        """Lists all files in the local directory recursively."""
        file_list = []
        for root, dirs, files in os.walk(directory):
            for file in files:
                # ignore hidden files
                if not file.startswith('.'):
                    file_list.append(os.path.join(root, file))
        return file_list
