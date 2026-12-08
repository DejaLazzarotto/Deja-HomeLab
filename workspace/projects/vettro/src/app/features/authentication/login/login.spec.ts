import { ComponentFixture, TestBed } from '@angular/core/testing';
import { Login } from './login';

describe('Login', () => {

  let component: Login;
  let fixture: ComponentFixture<Login>;

  beforeEach(async () => {

    await TestBed.configureTestingModule({
      imports: [Login]
    }).compileComponents();

    fixture = TestBed.createComponent(Login);
    component = fixture.componentInstance;

    fixture.detectChanges();

  });

  it('should create the login component', () => {
    expect(component).toBeTruthy();
  });

  it('should initialize with empty credentials', () => {
    expect(component.loginForm.controls.email.value).toBe('');
    expect(component.loginForm.controls.password.value).toBe('');
  });

  it('should reject an invalid email format', () => {
    component.loginForm.controls.email.setValue('invalid-email');

    expect(
      component.loginForm.controls.email.hasError('email')
    ).toBe(true);
  });

  it('should accept a valid email format', () => {
    component.loginForm.controls.email.setValue('teste@example.com');

    expect(
      component.loginForm.controls.email.valid
    ).toBe(true);
  });

  it('should initially hide the password', () => {
    expect(component.passwordVisible()).toBe(false);

    const input: HTMLInputElement =
      fixture.nativeElement.querySelector('#login-password');

    expect(input.type).toBe('password');
  });

  it('should toggle password visibility', () => {

    component.togglePasswordVisibility();
    fixture.detectChanges();

    const input: HTMLInputElement =
      fixture.nativeElement.querySelector('#login-password');

    expect(component.passwordVisible()).toBe(true);
    expect(input.type).toBe('text');

    component.togglePasswordVisibility();
    fixture.detectChanges();

    expect(component.passwordVisible()).toBe(false);
    expect(input.type).toBe('password');

  });

  it('should initially hide the login error message', () => {

    expect(component.loginError()).toBe('');

    expect(
      fixture.nativeElement.querySelector('.login-error')
    ).toBeNull();

  });

  it('should display the error when submitting empty credentials', () => {

    const button: HTMLButtonElement =
      fixture.nativeElement.querySelector('button[type="submit"]');

    button.click();
    fixture.detectChanges();

    const message: HTMLElement =
      fixture.nativeElement.querySelector('.login-error');

    expect(message).not.toBeNull();
    expect(message.textContent).toContain('Credenciais inválidas.');

  });

  it('should display the temporary error even with valid credentials', () => {

    component.loginForm.setValue({
      email: 'teste@example.com',
      password: 'test-password'
    });

    component.submit();
    fixture.detectChanges();

    expect(component.loginForm.valid).toBe(true);

    expect(component.loginError()).toBe(
      'Credenciais inválidas. Você pode criar uma conta ou clicar em "Esqueceu sua senha?".'
    );

  });

  it('should keep the registration button disabled', () => {

    const button: HTMLButtonElement =
      fixture.nativeElement.querySelector('.login-register-button');

    expect(button.disabled).toBe(true);

  });

  it('should keep the password recovery button disabled', () => {

    const button: HTMLButtonElement =
      fixture.nativeElement.querySelector('.login-forgot');

    expect(button.disabled).toBe(true);

  });

});
