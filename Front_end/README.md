# Fraud Detection ML System - Frontend

A professional React-based frontend for the Fraud Detection ML System. This application allows users to input transaction features and get real-time fraud predictions.

## Features

✅ **React Functional Components** - Modern, hooks-based React architecture  
✅ **Pure CSS Styling** - No external UI libraries, fully custom design  
✅ **Real-time Predictions** - Fetch API integration with backend  
✅ **Loading States** - Animated spinner during API calls  
✅ **Color-coded Results** - Red for fraud, green for normal transactions  
✅ **Error Handling** - Comprehensive error messages and validation  
✅ **Responsive Design** - Mobile-friendly layout  
✅ **Production-Ready** - Clean, maintainable code structure  

## File Structure

```
Front_end/
├── App.js           # Main React component with logic
├── App.css          # Complete styling (no external libraries)
├── index.js         # React DOM entry point
├── index.html       # HTML template
├── package.json     # Dependencies and scripts
└── README.md        # This file
```

## Setup Instructions

### 1. Install Dependencies

```bash
npm install
```

### 2. Configure Backend URL

Edit `App.js` and update the backend URL if needed (default: `http://localhost:5000`):

```javascript
const response = await fetch('http://localhost:5000/predict', {
```

### 3. Start the Development Server

```bash
npm start
```

The application will open at `http://localhost:3000`

### 4. Build for Production

```bash
npm run build
```

This creates an optimized production build in the `build` folder.

## How to Use

1. **Enter Features**: Input comma-separated numeric values in the textarea
2. **Click Predict**: Submit for fraud detection analysis
3. **View Results**: 
   - 🚨 **Red Alert**: Fraud detected
   - ✓ **Green Alert**: Normal transaction
4. **Clear**: Reset form for new prediction

### Example Input

```
0.5, 1000, 25.5, 0.2, 3
```

## Component Architecture

### App Component

**State Management:**
- `input` - User textarea input value
- `result` - Prediction result object
- `loading` - Loading state during API call
- `error` - Error message display

**Key Functions:**
- `handleInputChange()` - Updates input and clears errors
- `validateInput()` - Validates comma-separated numeric input
- `handlePredict()` - Calls backend API with features
- `handleClear()` - Resets all state

**Features:**
- ✓ Input validation with user feedback
- ✓ Error handling for network failures
- ✓ Disabled buttons during loading
- ✓ Clear visual feedback with animations

## Styling Architecture

### CSS Features

**Color Scheme:**
- Primary: `#667eea` (Purple)
- Success: `#48bb78` (Green)
- Error: `#f56565` (Red)
- Background: Gradient (135deg, #667eea to #764ba2)

**Components:**
- `.app-container` - Flex centered layout
- `.card` - Main content container with shadow
- `.alert` - Dynamic result/error display
- `.btn` - Interactive buttons with hover effects
- `.spinner` - Loading animation

**Responsive Breakpoints:**
- Desktop: Full width with padding
- Tablet (600px): Optimized spacing
- Mobile (400px): Compact layout

## API Integration

### Expected Backend Endpoint

**POST** `http://localhost:5000/predict`

**Request Body:**
```json
{
  "features": [0.5, 1000, 25.5, 0.2, 3]
}
```

**Response (Success):**
```json
{
  "prediction": 1,
  "probability": 0.95
}
```

**Response (Error):**
```json
{
  "error": "Invalid number of features"
}
```

## Error Handling

The application handles:
- ✓ Empty input
- ✓ Non-numeric values
- ✓ Network connection failures
- ✓ Server errors (5xx responses)
- ✓ Backend validation errors

## Browser Support

Works on all modern browsers:
- Chrome/Edge 90+
- Firefox 88+
- Safari 14+

## Development Tips

### Debugging

1. **Check Console**: `F12` → Console tab for errors
2. **Validate Input**: Ensure features match backend model
3. **Backend Status**: Verify backend is running on port 5000
4. **Network Tab**: Monitor API requests and responses

### Customization

Edit `App.css` to customize:
- Colors: Update CSS variables in selectors
- Fonts: Change `font-family` in `body` selector
- Layout: Modify `.app-container` and `.card` widths
- Animations: Update `@keyframes` definitions

## Performance Optimizations

- ✓ CSS animations (GPU-accelerated)
- ✓ Minimal re-renders with proper state management
- ✓ Clean event listeners (no memory leaks)
- ✓ Optimized button disable states

## Production Deployment

### Using Vercel (Recommended)

```bash
npm install -g vercel
vercel
```

### Using Netlify

```bash
npm run build
# Deploy 'build' folder to Netlify
```

### Using Traditional Hosting

```bash
npm run build
# Upload 'build' folder to your server
```

**Important**: Update backend URL for production environment.

## License

MIT

## Support

For issues or questions, contact the development team.
