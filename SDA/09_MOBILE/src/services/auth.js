/**
 * Auth Service - Quản lý xác thực cho Mobile Application SDA.
 */

const TOKEN_KEY = 'sda_mobile_token';
const USER_KEY = 'sda_mobile_user';

// Bộ nhớ tạm (demo)
const memoryStorage = {};

class AuthService {
  constructor() {
    this._token = null;
    this._user = null;
  }

  /**
   * Đăng nhập
   */
  async login(username, password) {
    username = (username || '').trim();

    // Demo accounts
    if (
      (username === 'admin' && password === 'admin123') ||
      (username === 'user' && password === 'user123')
    ) {
      this._token = 'demo-token';

      this._user = {
        username,
        name: username === 'admin' ? 'Administrator' : 'User',
        role: username === 'admin' ? 'ADMIN' : 'USER',
      };

      this._saveSession(this._token, this._user);

      return {
        access_token: this._token,
        user: this._user,
      };
    }

    throw new Error('Tên đăng nhập hoặc mật khẩu không đúng');
  }

  /**
   * Đăng xuất
   */
  async logout() {
    this._token = null;
    this._user = null;
    this._clearSession();
  }

  /**
   * Lấy token
   */
  async getToken() {
    if (this._token) {
      return this._token;
    }

    this._token = memoryStorage[TOKEN_KEY] || null;
    return this._token;
  }

  /**
   * Lấy user
   */
  async getUser() {
    if (this._user) {
      return this._user;
    }

    const data = memoryStorage[USER_KEY];

    if (!data) {
      return null;
    }

    try {
      this._user = JSON.parse(data);
    } catch {
      this._user = null;
    }

    return this._user;
  }

  /**
   * Kiểm tra đăng nhập
   */
  async isAuthenticated() {
    return !!(await this.getToken());
  }

  /**
   * Lưu session
   */
  _saveSession(token, user) {
    memoryStorage[TOKEN_KEY] = token;
    memoryStorage[USER_KEY] = JSON.stringify(user);
  }

  /**
   * Xóa session
   */
  _clearSession() {
    delete memoryStorage[TOKEN_KEY];
    delete memoryStorage[USER_KEY];
  }
}

export const authService = new AuthService();