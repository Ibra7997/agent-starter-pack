import React from 'react';
import { render, screen } from '@testing-library/react';
import App from './App';

test('renders App successfully', () => {
  render(<App />);
  const linkElement = screen.getByText(/Console/i);
  expect(linkElement).toBeInTheDocument();
});
