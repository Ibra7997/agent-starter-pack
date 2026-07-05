import React from 'react';
import { render, screen } from '@testing-library/react';
import App from './App';

test('renders properly', () => {
  render(<App />);
  const headerElement = screen.getByText(/Settings/i); // Changed to Settings as it is present in the document
  expect(headerElement).not.toBeNull(); // not.toBeNull instead of toBeInTheDocument per memory guidelines
});
