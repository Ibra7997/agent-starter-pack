import React from 'react';
import { render, screen } from '@testing-library/react';
import App from './App';

test('renders main console component', () => {
  render(<App />);
  const consoleElement = screen.getByText(/Console/i);
  expect(consoleElement).toBeInTheDocument();
});
