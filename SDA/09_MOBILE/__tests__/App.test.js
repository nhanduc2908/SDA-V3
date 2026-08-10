/**
 * Tests — Kiểm thử App component cho Mobile Application SDA.
 */

import React from 'react';
import {render, fireEvent, waitFor} from '@testing-library/react-native';

import App from '../App';

describe('App', () => {
  test('renders login screen initially', async () => {
    const {getByText, getByTestId} = render(<App />);

    // Chờ loading xong
    await waitFor(() => {
      expect(getByText('SDA Mobile')).toBeTruthy();
    });

    // Kiểm tra form đăng nhập
    expect(getByTestId('username-input')).toBeTruthy();
    expect(getByTestId('password-input')).toBeTruthy();
    expect(getByTestId('login-button')).toBeTruthy();
  });

  test('shows error on empty login', async () => {
    const {getByText, getByTestId} = render(<App />);

    await waitFor(() => {
      expect(getByTestId('login-button')).toBeTruthy();
    });

    fireEvent.press(getByTestId('login-button'));

    await waitFor(() => {
      expect(getByText('Vui lòng nhập tên đăng nhập và mật khẩu')).toBeTruthy();
    });
  });

  test('shows error on invalid credentials', async () => {
    const {getByText, getByTestId} = render(<App />);

    await waitFor(() => {
      expect(getByTestId('login-button')).toBeTruthy();
    });

    fireEvent.changeText(getByTestId('username-input'), 'admin');
    fireEvent.changeText(getByTestId('password-input'), 'wrong');
    fireEvent.press(getByTestId('login-button'));

    await waitFor(() => {
      expect(getByText('Tên đăng nhập hoặc mật khẩu không đúng')).toBeTruthy();
    });
  });

  test('logs in with valid credentials', async () => {
    const {getByText, getByTestId} = render(<App />);

    await waitFor(() => {
      expect(getByTestId('login-button')).toBeTruthy();
    });

    fireEvent.changeText(getByTestId('username-input'), 'admin');
    fireEvent.changeText(getByTestId('password-input'), 'admin123');
    fireEvent.press(getByTestId('login-button'));

    // Chờ chuyển sang màn hình chính
    await waitFor(() => {
      expect(getByText('Tổng quan')).toBeTruthy();
    });
  });
});
