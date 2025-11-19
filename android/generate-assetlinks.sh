#!/bin/bash
# Script to generate assetlinks.json with correct SHA256 fingerprint

set -e

echo "🔑 Generating Digital Asset Links (assetlinks.json)"
echo ""

# Check if keystore exists
KEYSTORE_PATH="./app/release.keystore"
if [ ! -f "$KEYSTORE_PATH" ]; then
    echo "❌ Keystore not found at: $KEYSTORE_PATH"
    echo ""
    echo "Please generate a keystore first:"
    echo "  keytool -genkey -v -keystore app/release.keystore \\"
    echo "    -alias emt-key -keyalg RSA -keysize 2048 -validity 10000"
    echo ""
    exit 1
fi

# Get keystore password
echo "🔐 Enter keystore password:"
read -s KEYSTORE_PASSWORD
echo ""

# Extract SHA256 fingerprint
echo "📋 Extracting SHA256 fingerprint..."
SHA256=$(keytool -list -v -keystore "$KEYSTORE_PATH" \
    -alias emt-key -storepass "$KEYSTORE_PASSWORD" 2>/dev/null | \
    grep "SHA256:" | \
    awk '{print $2}' | \
    tr -d ':')

if [ -z "$SHA256" ]; then
    echo "❌ Failed to extract SHA256 fingerprint"
    echo "Make sure the keystore password is correct and alias is 'emt-key'"
    exit 1
fi

echo "✅ SHA256 fingerprint: $SHA256"
echo ""

# Generate assetlinks.json
ASSETLINKS_FILE="../.well-known/assetlinks.json"
mkdir -p ../.well-known

cat > "$ASSETLINKS_FILE" <<EOF
[{
  "relation": ["delegate_permission/common.handle_all_urls"],
  "target": {
    "namespace": "android_app",
    "package_name": "com.sellini.emt",
    "sha256_cert_fingerprints": [
      "$SHA256"
    ]
  }
}]
EOF

echo "✅ Generated: $ASSETLINKS_FILE"
echo ""
echo "📤 Next steps:"
echo "  1. Commit and push the assetlinks.json file:"
echo "     git add ../.well-known/assetlinks.json"
echo "     git commit -m \"feat: Add Digital Asset Links for Android app\""
echo "     git push origin main"
echo ""
echo "  2. Verify it's accessible:"
echo "     https://ssellini.github.io/EMT/.well-known/assetlinks.json"
echo ""
echo "  3. Validate with Google's tool:"
echo "     https://developers.google.com/digital-asset-links/tools/generator"
echo ""
