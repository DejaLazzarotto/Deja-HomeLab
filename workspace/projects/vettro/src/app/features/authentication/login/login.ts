import { Component, signal } from '@angular/core';
import {
  FormControl,
  FormGroup,
  ReactiveFormsModule,
  Validators
} from '@angular/forms';

@Component({
  selector: 'app-login',
  imports: [ReactiveFormsModule],
  templateUrl: './login.html',
  styleUrl: './login.scss'
})
export class Login {

  readonly passwordVisible = signal(false);

  readonly loginError = signal('');

  readonly loginForm = new FormGroup({
    email: new FormControl('', {
      nonNullable: true,
      validators: [
        Validators.required,
        Validators.email
      ]
    }),

    password: new FormControl('', {
      nonNullable: true,
      validators: [
        Validators.required
      ]
    })
  });

  togglePasswordVisibility(): void {
    this.passwordVisible.update(value => !value);
  }

  submit(): void {
    this.loginError.set(
      'Credenciais inválidas. Você pode criar uma conta ou clicar em "Esqueceu sua senha?".'
    );

    // Comportamento visual temporario da Fase 02.
    // A autenticacao real sera implementada na Fase 03.
  }

}
