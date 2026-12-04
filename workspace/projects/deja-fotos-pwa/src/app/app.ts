import { Component, effect, inject, signal, untracked } from '@angular/core';

import { AuthenticationService } from './core/authentication/authentication.service';
import { AccessMonitoringService } from './core/access-monitoring/access-monitoring.service';
import { RouterOutlet } from '@angular/router';

import { AlbumMusicController } from './core/music/album-music-controller/album-music-controller';
import { AlbumMusicButtonComponent } from './shared/components/album-music-button/album-music-button';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet, AlbumMusicButtonComponent],
  templateUrl: './app.html',
  styleUrl: './app.scss',
})
export class App {
  protected readonly title = signal('deja-fotos-pwa');
  protected readonly albumMusic = inject(AlbumMusicController);

  private readonly authentication = inject(AuthenticationService);

  private readonly accessMonitoring = inject(AccessMonitoringService);

  private openedForUserId: string | null = null;

  constructor() {
    effect(() => {
      const user = this.authentication.user();
      const enabled = this.accessMonitoring.monitoringEnabled();

      if (!user) {
        this.openedForUserId = null;
        return;
      }

      if (!enabled || this.openedForUserId === user.id) {
        return;
      }

      this.openedForUserId = user.id;

      untracked(() => {
        this.accessMonitoring.record('app_open');
      });
    });
  }
}
