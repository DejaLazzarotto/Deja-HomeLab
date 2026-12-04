import {
  HttpBackend,
  HttpClient,
  HttpHeaders,
} from '@angular/common/http';

import {
  Injectable,
  computed,
  inject,
} from '@angular/core';

import {
  catchError,
  of,
  timeout,
} from 'rxjs';

import {
  AuthenticationService,
} from '../authentication/authentication.service';

export type AccessEventType =
  | 'app_open'
  | 'login'
  | 'logout'
  | 'photo_view'
  | 'video_play'
  | 'album_view'
  | 'person_view'
  | 'dates_view'
  | 'favorite_add'
  | 'favorite_remove';

interface AccessEventPayload {
  event_type: AccessEventType;
  resource_id?: string;
}

@Injectable({
  providedIn: 'root',
})
export class AccessMonitoringService {
  private readonly authentication = inject(AuthenticationService);

  private readonly http = new HttpClient(
    inject(HttpBackend),
  );

  private readonly endpoint = '/api/fotos/accesses/events';

  private readonly noticeVersion = '2';

  readonly monitoringEnabled = computed(() =>
    this.authentication.user() !== null &&
    this.authentication.canAccessFotos(),
  );

  private noticeStorageKey(): string | null {
    const user = this.authentication.user();

    if (!user) {
      return null;
    }

    return `vivaro.access-notice.${this.noticeVersion}.${user.id}`;
  }

  hasAcknowledgedNotice(): boolean {
    const key = this.noticeStorageKey();

    if (!key) {
      return false;
    }

    try {
      return localStorage.getItem(key) === 'acknowledged';
    } catch {
      return false;
    }
  }

  acknowledgeNotice(): boolean {
    const key = this.noticeStorageKey();

    if (!key) {
      return false;
    }

    try {
      localStorage.setItem(key, 'acknowledged');
      return true;
    } catch {
      return false;
    }
  }

  record(
    eventType: AccessEventType,
    resourceId?: string,
  ): void {
    const token = this.authentication.getAccessToken();

    if (
      !token ||
      !this.monitoringEnabled()
    ) {
      return;
    }

    const payload: AccessEventPayload = {
      event_type: eventType,
    };

    if (resourceId) {
      payload.resource_id = resourceId;
    }

    const headers = new HttpHeaders({
      Authorization: `Bearer ${token}`,
    });

    this.http
      .post<void>(
        this.endpoint,
        payload,
        { headers },
      )
      .pipe(
        timeout(5000),
        catchError(() => of(undefined)),
      )
      .subscribe();
  }
}
