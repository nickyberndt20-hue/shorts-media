#!/usr/bin/env bash
# One-time setup for a fresh session. Safe to re-run.
set -e
export SSL_CERT_FILE=${SSL_CERT_FILE:-$HOME/.ccr/ca-bundle.crt}
pip install --break-system-packages -q moderngl cairocffi piper-tts kokoro-onnx soundfile scipy pillow numpy 2>&1 | grep -v -i warning || true
mkdir -p ~/tts
# Main voice: Kokoro (am_adam). Model files come from GitHub releases.
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s ~/tts/$f ] || curl -sSL -f --cacert "$SSL_CERT_FILE" -o ~/tts/$f "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"
done
# Fallback voice: Piper ryan
for f in en_US-ryan-high.onnx en_US-ryan-high.onnx.json; do
  [ -s ~/tts/$f ] || curl -sSL -f --cacert "$SSL_CERT_FILE" -o ~/tts/$f "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/ryan/high/$f"
done
python3 -c "import moderngl; c=moderngl.create_standalone_context(backend='egl'); print('GL ok:', c.info['GL_RENDERER'])"
ls /usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf /usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf
echo "setup ok"
