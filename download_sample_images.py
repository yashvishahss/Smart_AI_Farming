"""
Script to help you get sample crop disease images for testing
"""

print("=" * 60)
print("Sample Crop Disease Images - Download Guide")
print("=" * 60)

print("\n📥 Where to get FREE sample images:\n")

print("1. PlantVillage Dataset (Best Option)")
print("   URL: https://www.kaggle.com/datasets/emmarex/plantdisease")
print("   - 50,000+ images of healthy and diseased crops")
print("   - Multiple disease types")
print("   - High quality images")
print("   - Free to download\n")

print("2. Google Images (Quick Testing)")
print("   Search terms to try:")
print("   - 'tomato leaf blight'")
print("   - 'wheat rust disease'")
print("   - 'potato late blight'")
print("   - 'corn leaf spot'")
print("   - 'rice bacterial blight'\n")

print("3. Agricultural Research Websites")
print("   - USDA Plant Disease Database")
print("   - University Extension Services")
print("   - Agricultural Research Centers\n")

print("4. Create Your Own (If you have plants)")
print("   - Take photos of any plant leaves")
print("   - Use your smartphone camera")
print("   - Natural lighting works best\n")

print("=" * 60)
print("Quick Test Images")
print("=" * 60)

print("\n🎨 OR - Generate a simple test image:\n")

try:
    from PIL import Image, ImageDraw, ImageFont
    import numpy as np
    import os
    
    # Create sample images folder
    if not os.path.exists('sample_images'):
        os.makedirs('sample_images')
    
    # Generate sample images
    samples = [
        ("healthy_leaf.jpg", (100, 200, 100), "Healthy Leaf"),
        ("diseased_leaf_1.jpg", (150, 100, 50), "Brown Spots"),
        ("diseased_leaf_2.jpg", (200, 150, 100), "Yellow Patches"),
        ("rust_leaf.jpg", (180, 120, 60), "Rust-like"),
    ]
    
    for filename, color, label in samples:
        # Create a simple leaf-like image
        img = Image.new('RGB', (400, 400), color)
        draw = ImageDraw.Draw(img)
        
        # Add some texture (spots)
        for _ in range(20):
            x = np.random.randint(50, 350)
            y = np.random.randint(50, 350)
            size = np.random.randint(10, 30)
            spot_color = tuple(np.array(color) - np.random.randint(20, 50, 3))
            draw.ellipse([x, y, x+size, y+size], fill=spot_color)
        
        # Add label
        draw.text((10, 10), label, fill=(255, 255, 255))
        
        # Save
        filepath = os.path.join('sample_images', filename)
        img.save(filepath)
        print(f"✅ Created: {filepath}")
    
    print(f"\n🎉 Sample images created in 'sample_images' folder!")
    print("You can now test the app with these images.\n")
    
except ImportError:
    print("⚠️ PIL/Pillow not installed. Install it with:")
    print("   pip install pillow")
    print("\nOr download real images from the sources above.\n")

print("=" * 60)
print("How to Use")
print("=" * 60)
print("\n1. Run the Streamlit app: streamlit run app.py")
print("2. Go to '🔬 Disease Detection' page")
print("3. Upload any of the sample images")
print("4. Click 'Analyze for Disease'")
print("5. See the results!\n")

print("💡 Tip: For best results, use real crop disease images")
print("   from PlantVillage dataset or Google Images.\n")
