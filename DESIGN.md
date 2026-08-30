---
name: Academic Heritage
colors:
  surface: '#fbf9f8'
  surface-dim: '#dbd9d9'
  surface-bright: '#fbf9f8'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f5f3f3'
  surface-container: '#efeded'
  surface-container-high: '#eae8e7'
  surface-container-highest: '#e4e2e2'
  on-surface: '#1b1c1c'
  on-surface-variant: '#43474e'
  inverse-surface: '#303030'
  inverse-on-surface: '#f2f0f0'
  outline: '#74777f'
  outline-variant: '#c4c6d0'
  surface-tint: '#455f8a'
  primary: '#000e24'
  on-primary: '#ffffff'
  primary-container: '#00234b'
  on-primary-container: '#718bb9'
  inverse-primary: '#adc7f8'
  secondary: '#3b6934'
  on-secondary: '#ffffff'
  secondary-container: '#b9eeab'
  on-secondary-container: '#3f6d38'
  tertiary: '#0e0e0d'
  on-tertiary: '#ffffff'
  tertiary-container: '#232422'
  on-tertiary-container: '#8b8b88'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#d6e3ff'
  primary-fixed-dim: '#adc7f8'
  on-primary-fixed: '#001b3d'
  on-primary-fixed-variant: '#2c4771'
  secondary-fixed: '#bcf0ae'
  secondary-fixed-dim: '#a1d494'
  on-secondary-fixed: '#002201'
  on-secondary-fixed-variant: '#23501e'
  tertiary-fixed: '#e4e2de'
  tertiary-fixed-dim: '#c8c6c3'
  on-tertiary-fixed: '#1b1c1a'
  on-tertiary-fixed-variant: '#474744'
  background: '#fbf9f8'
  on-background: '#1b1c1c'
  surface-variant: '#e4e2e2'
typography:
  display-lg:
    fontFamily: Montserrat
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Montserrat
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
  headline-lg-mobile:
    fontFamily: Montserrat
    fontSize: 28px
    fontWeight: '600'
    lineHeight: 34px
  headline-md:
    fontFamily: Montserrat
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  body-lg:
    fontFamily: Source Serif 4
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Source Serif 4
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  label-md:
    fontFamily: Montserrat
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
    letterSpacing: 0.01em
  caption:
    fontFamily: Montserrat
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 16px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 8px
  container-max: 1280px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 40px
---

## Brand & Style
The design system for the school centers on a "Modern Academic" aesthetic, blending the prestige of traditional education with a warm, inclusive community feel. The visual direction balances the authority of a public institution with the approachability required for parents and students.

The style leverages **Corporate Modern** foundations—reliability, balance, and structure—infused with **Minimalist** whitespace to ensure clarity and focus. The emotional goal is to evoke feelings of safety, professional excellence, and organic growth through a clean, light-filled interface.

## Colors
This design system utilizes a high-contrast palette to ensure accessibility and hierarchy:

*   **Primary (Deep Navy):** Used for headers, primary buttons, and navigational elements to establish institutional trust.
*   **Secondary (Forest Green):** Used for success states, growth-oriented call-to-actions, and accent illustrations to symbolize progress and vitality.
*   **Tertiary (Warm Cream):** Applied as a subtle background alternative to pure white, softening the interface and making long-form reading more comfortable.
*   **Neutral:** A dark charcoal for body text and a range of soft greys for borders and disabled states.

## Typography
The typography strategy pairings reflect the school's dual nature:
*   **Headings:** Montserrat provides a geometric, confident, and contemporary feel. Use bold weights for primary titles to command attention and semi-bold for subheaders.
*   **Body:** Source Serif 4 is selected for its exceptional legibility in long-form educational content. Its classic proportions feel authoritative yet "bookish" and inviting.
*   **Labels/UI:** Montserrat is used at smaller scales for UI components like buttons and tags to maintain a clean, functional appearance.

## Layout & Spacing
The layout follows a **Fixed Grid** model on desktop to maintain an editorial, structured feel, transitioning to a fluid model for mobile devices.

*   **Grid:** A 12-column system is used for desktop (1280px max-width). Elements should align to these columns to create a sense of order.
*   **Rhythm:** Vertical spacing should follow 8px increments. Use larger gaps (64px+) between major sections (e.g., "Our Mission" vs "Recent News") to provide visual breathing room.
*   **Padding:** Card components and containers should use generous internal padding (min 24px) to avoid a cramped, "bureaucratic" look.

## Elevation & Depth
Depth is created through **Tonal Layers** and **Ambient Shadows** rather than harsh borders.

*   **Surfaces:** Use the Warm Cream (`#FDFBF7`) for the main background. Content "Cards" should be pure white to subtly pop from the background.
*   **Shadows:** Shadows are highly diffused and soft. Use a 10% opacity version of the Primary Navy for shadows to give them a natural, integrated feel.
*   **Dividers:** Use thin, low-contrast lines (`#E5E5E5`) to separate content items within lists or form groups.

## Shapes
A **Rounded** shape language is applied across the system to soften the "institutional" edge of the school. 

*   **Primary UI:** 0.5rem (8px) corners are the standard for buttons, input fields, and small cards.
*   **Large Containers:** Use 1rem (16px) or 1.5rem (24px) for featured sections or hero image containers to create a welcoming, "framed" effect.
*   **Interactive Elements:** Hover states should not change the corner radius but may slightly increase shadow depth to indicate tactility.

## Components
Consistent component styling reinforces the school's professional identity:

*   **Buttons:** Primary buttons use the Navy background with white Montserrat text. Secondary buttons use a Forest Green outline. All buttons feature 8px rounded corners and a subtle lift shadow on hover.
*   **Cards:** Use white backgrounds with 16px rounded corners. Apply a "Level 1" soft shadow. Cards for "Events" should feature a Forest Green top-accent border.
*   **Input Fields:** Use a light grey border that transitions to the Primary Navy on focus. Labels should be Montserrat Semi-bold.
*   **Chips/Badges:** Used for grade levels (e.g., "Grade 5") or subject categories. These should have a pill shape and use desaturated versions of the Forest Green or Navy to remain subtle.
*   **Lists:** News and announcement lists should use generous vertical padding with a thin horizontal divider and a "Read More" link in the secondary color.