# برومبت Flow لطبقة الشهب (للدمج بـ Screen / Lighten)

ارفع صورتك (الصورة الأصلية) مع الصورة المرجعية في Flow كـ "Ingredients / Reference"، ثم استخدم البرومبت التالي:

```
Create a separate overlay layer, exactly 2000x1331 pixels (same size and framing as the uploaded night-sky photo), containing ONLY meteors on a PURE SOLID BLACK background (#000000). No stars, no nebula, no Milky Way, no landscape, no horizon, no text, no watermark — everything except the meteor streaks must be absolute black so the layer can be blended in Photoshop with Screen or Lighten mode.

Meteor style: a Geminid meteor shower exactly like the reference image — 40 to 55 thin, sharp, straight meteor streaks of varying lengths (short 40px, medium 150px, a few long 350-450px). Each streak is needle-shaped: faint and thin at its start, brightest and slightly thicker around two-thirds of its length, then tapering to a fine point. Colors are mostly bright white with subtle green and pale blue tints, very soft thin glow around the brightest ones. No blur trails, no fireworks, no lens flares.

Placement: all meteors radiate outward from a single radiant point located in the upper-left-center of the frame, at about 30% from the left and 35% from the top (just above the very bright star/planet in the original photo, in Gemini). Meteors do not start at the radiant itself — they begin some distance away and point directly away from it, spread in all directions, more density nearer the radiant, longer streaks farther from it. Keep every meteor above the horizon line: the bottom 20% of the frame (below about y = 1045px) must be completely black.

Output: photorealistic astrophotography meteor streaks, high resolution, pure black background, overlay layer only.
```

## ملاحظات
- لو أضاف Flow نجوماً أو سماء في الخلفية، أضف في آخر البرومبت: `Background must be 100% flat black, zero noise, zero stars.`
- في الفوتوشوب: ضع الطبقة فوق الصورة ← Blend Mode = **Screen** (أنعم) أو **Lighten** (أحدّ) ← اضبط Opacity، واستعمل Mask لمسح أي شهاب يقع فوق الأرض.
- لتحسين الواقعية: Levels على الطبقة لتصفية الخلفية للأسود التام قبل الدمج.
