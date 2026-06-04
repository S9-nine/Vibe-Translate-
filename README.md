# LinguaSwift — Interactive Real-time Translator

LinguaSwift is a sleek, premium, and highly interactive English-to-Kannada & English-to-Hindi translator that updates instantly as you type.

Developed using standard HTML5, CSS3, and JavaScript, it features a glassmorphic dark theme, Text-to-Speech playback, keyboard shortcuts, and smooth interactive animations that react directly to your mouse movements.

## Features

- **Interactive Spotlight & Glows**: A dynamic radial gradient spotlight tracks your mouse across the application background, highlighting elements organically.
- **Mouse Trail Canvas Particles**: A performant background canvas trails the cursor with floating interactive linguistic symbols (`A`, `क`, `अ`, `🌐`, `✨`, `文`, `💬`) that drift and fade smoothly.
- **3D Interactive Tilt Card**: Hovering over the main container rotates it in 3D perspective based on your mouse coordinate offset, providing a high-end tactile feel.
- **Text-to-Speech (TTS) Voice Synthesis**: Read translated outputs aloud in Kannada (`kn-IN`) and Hindi (`hi-IN`) with standard audio controls.
- **Glassmorphic UI & Vibrant Gradients**: Curated color palettes with backdrop blur filters, glowing input outlines, character indicators, and animated SVG icons.
- **Custom Toast System**: Soft, elegant notification banners alert the user on clear, copy, or network error events.
- **Power User Shortcuts**:
  - `Ctrl + Enter` to instantly copy Kannada translation
  - `Ctrl + Shift + Enter` to instantly copy Hindi translation
  - `Esc` inside text area to clear everything

## Quick Start

You can run LinguaSwift locally in your web browser. 

### Launching via Windows Batch File
Double-click the **`Start_Translator.bat`** file in this directory. It automatically spins up a local python server on an open port and launches your default browser.

### Launching via Python Directly
Alternatively, run the start script directly from your terminal:
```bash
python start_app.py
```

## Tech Stack
- **Structure**: HTML5
- **Styling**: Vanilla CSS3 Custom Design System (HSL tokens, Glassmorphism)
- **Logic**: Vanilla ES6+ Javascript
- **APIs**:
  - Client-side MyMemory and Lingva Translate free endpoint integration.
  - Web Speech Synthesis API (native browser Text-to-Speech).
  - Clipboard API.
  - HTML5 Canvas rendering API.
