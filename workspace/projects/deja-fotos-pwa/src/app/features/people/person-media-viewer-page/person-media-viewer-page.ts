import {
  ChangeDetectionStrategy,
  Component,
  OnDestroy,
  OnInit,
  inject,
  signal,
} from '@angular/core';

import { HttpClient } from '@angular/common/http';
import { ActivatedRoute, Router } from '@angular/router';

import { firstValueFrom } from 'rxjs';

import { AccessMonitoringService } from '../../../core/access-monitoring/access-monitoring.service';
import { FavoritesService } from '../../../core/favorites/favorites.service';

interface MediaResponse {
  id: string;
  media_type: 'image' | 'video';
  is_animated: boolean;
  original_date: string | null;
  original_name: string;
}

interface PersonMediaListResponse {
  items: readonly MediaResponse[];
  page: number;
  page_size: number;
  total: number;
  total_pages: number;
}

const PAGE_SIZE = 30;
const PREFETCH_THRESHOLD = 5;

@Component({
  selector: 'app-person-media-viewer-page',
  standalone: true,
  templateUrl: './person-media-viewer-page.html',
  styleUrl: './person-media-viewer-page.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class PersonMediaViewerPageComponent
  implements OnInit, OnDestroy
{
  private readonly http = inject(HttpClient);

  private readonly favoritesService = inject(FavoritesService);

  private readonly accessMonitoring = inject(AccessMonitoringService);

  private readonly route = inject(ActivatedRoute);

  private readonly router = inject(Router);

  private objectUrl: string | null = null;

  private touchStartX: number | null = null;

  private touchStartY: number | null = null;

  private currentPage = 0;

  private totalPages = 0;

  private loadingMore = false;

  readonly selectedYear = signal<number | null>(null);
  readonly selectedMonth = signal<number | null>(null);
  readonly withoutDate = signal(false);

  readonly personId = signal<string | null>(null);

  readonly mediaId = signal<string | null>(null);

  readonly media = signal<MediaResponse | null>(null);

  readonly personMedia = signal<readonly MediaResponse[]>([]);

  readonly currentIndex = signal(-1);

  readonly total = signal(0);

  readonly mediaUrl = signal<string | null>(null);

  readonly isFavorite = signal(false);

  readonly favoriteLoading = signal(false);

  readonly favoriteSaving = signal(false);

  readonly loading = signal(true);

  readonly error = signal<string | null>(null);

  async ngOnInit(): Promise<void> {
    const personId =
      this.route.snapshot.paramMap.get('personId');

    const mediaId =
      this.route.snapshot.paramMap.get('mediaId');

    if (!personId || !mediaId) {
      this.error.set('Mídia inválida.');
      this.loading.set(false);

      return;
    }

    const params = this.route.snapshot.queryParamMap;
    const yearValue = params?.get('year') ?? null;
    const monthValue = params?.get('month') ?? null;
    const withoutDate = params?.get('without_date') === 'true';

    const year = yearValue === null ? null : Number(yearValue);
    const month = monthValue === null ? null : Number(monthValue);

    if (
      (year !== null &&
        (!Number.isInteger(year) || year < 1 || year > 9999)) ||
      (month !== null &&
        (!Number.isInteger(month) || month < 1 || month > 12)) ||
      (month !== null && year === null) ||
      (withoutDate && (year !== null || month !== null))
    ) {
      this.error.set('Período inválido.');
      this.loading.set(false);
      return;
    }

    this.personId.set(personId);
    this.mediaId.set(mediaId);
    this.selectedYear.set(year);
    this.selectedMonth.set(month);
    this.withoutDate.set(withoutDate);

    try {
      await this.loadUntilMediaFound(mediaId);

      await this.loadCurrentMedia();
    } catch {
      this.error.set(
        'Não foi possível carregar a mídia.',
      );
    } finally {
      this.loading.set(false);
    }
  }

  recordVideoPlayback(): void {
    const media = this.media();

    if (
      media?.media_type === 'video' &&
      this.mediaId() === media.id
    ) {
      this.accessMonitoring.record('video_play', media.id);
    }
  }

  ngOnDestroy(): void {
    this.revokeObjectUrl();
  }

  goBack(): void {
    const personId = this.personId();

    if (!personId) {
      void this.router.navigateByUrl('/people');

      return;
    }

    void this.router.navigate(
      ['/people', personId],
      { queryParams: this.periodParams() },
    );
  }

  async showPrevious(): Promise<void> {
    const index = this.currentIndex();

    if (index <= 0) {
      return;
    }

    await this.changeMedia(index - 1);
  }

  async showNext(): Promise<void> {
    const index = this.currentIndex();

    const items = this.personMedia();

    if (index < 0) {
      return;
    }

    if (
      index >=
      items.length - PREFETCH_THRESHOLD
    ) {
      await this.loadNextPage();
    }

    const updatedItems =
      this.personMedia();

    if (
      index >=
      updatedItems.length - 1
    ) {
      return;
    }

    await this.changeMedia(index + 1);
  }

  onTouchStart(event: TouchEvent): void {
    const touch = event.changedTouches[0];

    if (!touch) {
      return;
    }

    this.touchStartX = touch.clientX;
    this.touchStartY = touch.clientY;
  }

  async onTouchEnd(
    event: TouchEvent,
  ): Promise<void> {
    if (
      this.touchStartX === null ||
      this.touchStartY === null
    ) {
      return;
    }

    const touch = event.changedTouches[0];

    if (!touch) {
      this.resetTouch();

      return;
    }

    const deltaX =
      touch.clientX - this.touchStartX;

    const deltaY =
      touch.clientY - this.touchStartY;

    this.resetTouch();

    const minimumSwipeDistance = 50;

    if (
      Math.abs(deltaX) <
      minimumSwipeDistance
    ) {
      return;
    }

    if (
      Math.abs(deltaX) <=
      Math.abs(deltaY)
    ) {
      return;
    }

    if (deltaX < 0) {
      await this.showNext();

      return;
    }

    await this.showPrevious();
  }

  private async loadUntilMediaFound(
    mediaId: string,
  ): Promise<void> {
    let page = 1;

    while (true) {
      await this.loadPage(page);

      const index =
        this.personMedia().findIndex(
          (item) => item.id === mediaId,
        );

      if (index >= 0) {
        this.currentIndex.set(index);

        return;
      }

      if (page >= this.totalPages) {
        throw new Error(
          'Mídia não encontrada para esta pessoa.',
        );
      }

      page += 1;
    }
  }

  private async loadNextPage(): Promise<void> {
    if (
      this.loadingMore ||
      this.currentPage >=
        this.totalPages
    ) {
      return;
    }

    this.loadingMore = true;

    try {
      await this.loadPage(
        this.currentPage + 1,
      );
    } finally {
      this.loadingMore = false;
    }
  }

  private async loadPage(
    page: number,
  ): Promise<void> {
    const personId = this.personId();

    if (!personId) {
      throw new Error('Pessoa inválida.');
    }

    const response =
      await firstValueFrom(
        this.http.get<PersonMediaListResponse>(
          `/api/fotos/people/${personId}/media`,
          {
            params: {
              page,
              page_size: PAGE_SIZE,
              ...this.periodParams(),
            },
          },
        ),
      );

    if (page === 1) {
      this.personMedia.set(
        response.items,
      );
    } else {
      this.personMedia.update(
        (current) => [
          ...current,
          ...response.items,
        ],
      );
    }

    this.currentPage = response.page;
    this.totalPages =
      response.total_pages;

    this.total.set(response.total);
  }

  private async changeMedia(
    index: number,
  ): Promise<void> {
    const item =
      this.personMedia()[index];

    if (!item) {
      return;
    }

    this.loading.set(true);
    this.error.set(null);

    try {
      this.currentIndex.set(index);
      this.mediaId.set(item.id);

      await this.loadCurrentMedia();

      const personId =
        this.personId();

      if (personId) {
        await this.router.navigate(
          [
            '/people',
            personId,
            'media',
            item.id,
          ],
          {
            replaceUrl: true,
            queryParams: this.periodParams(),
          },
        );
      }
    } catch {
      this.error.set(
        'Não foi possível carregar a mídia.',
      );
    } finally {
      this.loading.set(false);
    }
  }

  private async loadCurrentMedia(): Promise<void> {
    const index = this.currentIndex();

    const item =
      this.personMedia()[index];

    if (!item) {
      throw new Error('Mídia inválida.');
    }

    const media =
      await firstValueFrom(
        this.http.get<MediaResponse>(
          `/api/fotos/media/${item.id}`,
        ),
      );

    this.media.set(media);

    void this.refreshFavorite(media.id);

    await this.loadMediaBlob(media);

    if (
      media.media_type === 'image' &&
      this.mediaId() === media.id
    ) {
      this.accessMonitoring.record('photo_view', media.id);
    }
  }

  private async loadMediaBlob(
    media: MediaResponse,
  ): Promise<void> {
    const derivative =
      media.media_type === 'image' && media.is_animated
        ? 'original'
        : 'preview';

    const blob =
      await firstValueFrom(
        this.http.get(
          `/api/fotos/media/${media.id}/${derivative}`,
          {
            responseType: 'blob',
          },
        ),
      );

    this.revokeObjectUrl();

    this.objectUrl =
      URL.createObjectURL(blob);

    this.mediaUrl.set(
      this.objectUrl,
    );
  }

  private revokeObjectUrl(): void {
    if (!this.objectUrl) {
      return;
    }

    URL.revokeObjectURL(
      this.objectUrl,
    );

    this.objectUrl = null;
  }

  private favoriteRequestVersion = 0;

  private readonly favoriteSavingMediaIds = new Set<string>();

  private async refreshFavorite(mediaId: string): Promise<void> {
    const version = ++this.favoriteRequestVersion;

    this.isFavorite.set(false);
    this.favoriteSaving.set(
      this.favoriteSavingMediaIds.has(mediaId),
    );
    this.favoriteLoading.set(true);

    try {
      const favorite = await this.favoritesService.isFavorite(mediaId);

      if (version === this.favoriteRequestVersion && this.mediaId() === mediaId) {
        this.isFavorite.set(favorite);
      }
    } catch {
      if (version === this.favoriteRequestVersion && this.mediaId() === mediaId) {
        this.isFavorite.set(false);
      }
    } finally {
      if (version === this.favoriteRequestVersion) {
        this.favoriteLoading.set(false);
      }
    }
  }

  async toggleFavorite(): Promise<void> {
    const mediaId = this.mediaId();

    if (!mediaId || this.favoriteLoading() || this.favoriteSavingMediaIds.has(mediaId)) {
      return;
    }

    const version = this.favoriteRequestVersion;
    const shouldAdd = !this.isFavorite();

    this.favoriteSavingMediaIds.add(mediaId);
    this.favoriteSaving.set(true);

    try {
      if (shouldAdd) {
        await this.favoritesService.add(mediaId);
      } else {
        await this.favoritesService.remove(mediaId);
      }

      if (version === this.favoriteRequestVersion && this.mediaId() === mediaId) {
        this.isFavorite.set(shouldAdd);
      }
    } catch {
      if (version === this.favoriteRequestVersion && this.mediaId() === mediaId) {
        void this.refreshFavorite(mediaId);
      }
    } finally {
      this.favoriteSavingMediaIds.delete(mediaId);
      this.favoriteSaving.set(
        this.favoriteSavingMediaIds.has(this.mediaId() ?? ''),
      );
    }
  }
  private periodParams(): Record<string, string | number | boolean> {
    if (this.withoutDate()) {
      return { without_date: true };
    }

    const year = this.selectedYear();
    const month = this.selectedMonth();

    if (year === null) return {};
    if (month === null) return { year };

    return { year, month };
  }
  private resetTouch(): void {
    this.touchStartX = null;
    this.touchStartY = null;
  }
}