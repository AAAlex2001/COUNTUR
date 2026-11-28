import { useState, type FormEvent } from "react";
import { estimateDelivery, type DeliveryTariff, type Shipment } from "@/entities/delivery";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";

/** Рассчитать тарифы доставки. */
export function useDeliveryEstimate() {
  const [pending, setPending] = useState(false);
  const [tariffs, setTariffs] = useState<DeliveryTariff[]>([]);
  const toast = useToast();

  /** Проверить параметры посылки. */
  function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (pending) return;

    const form = event.currentTarget;
    const invalid = form.querySelector<HTMLInputElement>("input:invalid");
    if (invalid) {
      invalid.focus();
      toast({ text: `${invalid.getAttribute("aria-label")}. ${invalid.validationMessage}`, tone: "error" });
      return;
    }

    const fields = new FormData(form);
    const city = String(fields.get("city") ?? "").trim();
    if (city.length < 2) {
      toast({ text: "Введите город или почтовый индекс", tone: "error" });
      return;
    }

    void calculate({
      city,
      weight: Number(fields.get("weight")),
      length: Number(fields.get("length")),
      width: Number(fields.get("width")),
      height: Number(fields.get("height")),
    });
  }

  /** Запросить тарифы СДЭК. */
  async function calculate(shipment: Shipment) {
    setPending(true);
    setTariffs([]);
    try {
      const offers = await estimateDelivery(shipment);
      setTariffs(offers);
      if (offers.length === 0) {
        toast({ text: "Для этой посылки тарифов нет", tone: "error" });
        return;
      }
      toast({ text: "Стоимость и сроки доставки рассчитаны" });
    } catch (error) {
      toast({ text: errorMessage(error, "Ошибка расчёта доставки"), tone: "error" });
    } finally {
      setPending(false);
    }
  }

  /** Сбросить предыдущий расчёт. */
  function clearTariffs() {
    if (tariffs.length > 0) setTariffs([]);
  }

  return { pending, tariffs, submit, clearTariffs };
}
