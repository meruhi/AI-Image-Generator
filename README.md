# AI Image Generator

A Python-based desktop application that generates images from text prompts using the Stability AI image-generation API. It provides a graphical user interface to enter prompts, select image dimensions, browse generated images, revisit previous prompts, and save selected images.

## Features

- Generate images from text prompts.
- Select image dimensions from predefined options.
- Browse generated images in a scrollable gallery.
- Select and save generated images in PNG or JPEG format.
- Maintain prompt history.
- Regenerate images using previously entered prompts.
- Dark-themed desktop user interface.

## Technology Stack

| Technology | Purpose |

| Python                | Core programming language |
| Tkinter               | Desktop GUI development |
| ttkbootstrap          | Themed GUI components |
| Stability AI API      | Text-to-image generation |
| Stable Diffusion XL   | Image generation model/API endpoint |
| Requests              | API communication |
| Pillow (PIL)          | Image processing and saving |
| python-dotenv         | Environment variable management |

## Project Structure

AI-Image-Generator/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

## Requirements

- Python 3.9 or later
- Internet connection
- Stability AI account
- Valid Stability AI API key with access to the configured image-generation endpoint

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/meruhi/AI-Image-Generator.git
cd AI-Image-Generator
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API Key

Create a `.env` file in the project root directory and add your Stability AI API key:

```env
STABILITY_API_KEY=your_stability_api_key_here
```

Do not upload the `.env` file or expose your API key publicly.

### 5. Run the Application

```bash
python main.py
```

## How It Works

1. The user enters a text prompt describing the desired image.
2. The user selects the required image dimensions.
3. The application sends the prompt and generation settings to the Stability AI API.
4. The API generates an image and returns it as Base64-encoded data.
5. The application decodes and displays the generated image in the gallery.
6. The user can select an image and save it locally.
7. Previously entered prompts can be selected from the prompt history and used to generate images again.

## Application Modules

### 1. Image Generation
Generates images from text prompts using the Stability AI API.

### 2. Prompt History
Maintains a list of previously used prompts and allows users to regenerate images.

### 3. Generated Image Gallery
Displays generated images in a scrollable gallery and allows image selection.

### 4. Image Saving
Allows users to save selected generated images in PNG or JPEG format.

### 5. Graphical User Interface
Provides a desktop interface using Tkinter and ttkbootstrap with a dark theme.

## Security

- API keys are stored in a local `.env` file.
- Environment files are excluded through `.gitignore`.
- API credentials should never be hard-coded or uploaded to GitHub.
- Exposed API keys should be revoked and replaced.

## Limitations

- An active internet connection is required.
- A valid Stability AI API key is required.
- API usage may be subject to provider pricing and usage limits.
- Image generation time depends on network connectivity and API response time.
- Prompt history and generated images are stored in memory and are cleared when the application closes.

## Future Enhancements

- Add a progress indicator during image generation.
- Store prompt history permanently.
- Add image deletion and gallery management.
- Provide additional image-generation settings.
- Improve API error handling and compatibility.

## Authors

- Jayesh Pawar
- Ruhi Ahirrao
- Rohit Bhavsar

## Acknowledgement

We acknowledge Stability AI for providing the image-generation API used in this project.

