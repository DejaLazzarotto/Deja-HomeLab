import {
  Component,
  computed,
  inject,
  signal,
} from '@angular/core';

import {
  AuthenticationService,
} from '../../../core/authentication/authentication.service';

import {
  AccessMonitoringService,
} from '../../../core/access-monitoring/access-monitoring.service';

@Component({
  selector: 'app-access-notice',
  standalone: true,
  templateUrl: './access-notice.html',
  styleUrl: './access-notice.scss',
})
export class AccessNoticeComponent {
  private readonly authentication = inject(
    AuthenticationService,
  );

  private readonly monitoring = inject(
    AccessMonitoringService,
  );

  private readonly dismissedUserId = signal<string | null>(
    null,
  );

  private readonly acknowledgedUserId = signal<string | null>(
    null,
  );

  protected readonly visible = computed(() => {
    const user = this.authentication.user();

    if (!user || !this.authentication.canAccessFotos()) {
      return false;
    }

    if (
      this.dismissedUserId() === user.id ||
      this.acknowledgedUserId() === user.id
    ) {
      return false;
    }

    return !this.monitoring.hasAcknowledgedNotice();
  });

  protected readonly storageError = signal(false);

  protected acknowledge(): void {
    const user = this.authentication.user();

    if (!user) {
      return;
    }

    if (!this.monitoring.acknowledgeNotice()) {
      this.storageError.set(true);
      return;
    }

    this.storageError.set(false);
    this.acknowledgedUserId.set(user.id);
  }

  protected dismiss(): void {
    const user = this.authentication.user();

    if (user) {
      this.dismissedUserId.set(user.id);
    }

    this.storageError.set(false);
  }
}
